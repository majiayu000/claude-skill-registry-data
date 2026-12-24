---
name: http-client-retry
description: Fetch from HTTP APIs and pages in F# with a reused HttpClient, mapping status and network failures to domain errors, retrying only repeatable operations with per-attempt timeouts, and joining base URLs and paging safely. Use when writing or reviewing F# code that calls an external API, downloads pages or files, or waits for a service to start.
user-invocable: false
---

# HTTPの取得は失敗を分類してからやり直す

F#で外部のAPIやページを取得するときは、
失敗を分類して、繰り返してよい操作だけをやり直してください。
やり直しと打ち切りは[Polly](https://www.pollydocs.org/)のパイプラインで書きます。
パッケージは`Polly.Core`です。

JSONとレコードの対応は[fsharp-tasuke:json-record](../json-record/SKILL.md)に従います。
ここでは転送の失敗、やり直し、打ち切り、接続の寿命、URLの組み立て、ページングを扱います。

## やり直す前に決めること

繰り返してよい操作かどうかを先に決めます。
取得や起動の確認は、繰り返しても副作用がありません。
作成や更新のPOSTは、応答が返らなかった時にサーバの側で処理されたのかが分からないので、
無条件にはやり直しません。二重に登録されることがあります。

やり直す目的で、対象にする失敗と間隔を変えます。

- 一時的な不調をやり過ごすなら、
  接続の失敗と408と429と5xxだけを対象にして、間隔を延ばしながらやり直します。
  それ以外の4xxは要求そのものの問題なので、やり直しても結果は変わりません。
- サービスの起動を待つなら、
  接続の失敗も成功以外のステータスも広く対象にして、一定の間隔でやり直します。
- 条件を変えて別の結果を引き直す処理は、同じ要求の繰り返しではないので、
  上の2つとは別の関数にします。

間隔と回数は、全体でどれだけ待てるのかから決めて、決めた理由を定数のコメントに書きます。
APIが`Retry-After`ヘッダを返すなら、それに従います。
多数のクライアントが同時に同じ相手へ送る構成では、間隔へ乱数を足します。

相手のAPIが求める要求の間隔は、やり直しの間隔とは別に守ります。

## 失敗をドメインの例外へ写像する

成功以外のステータスは、URLとステータスを持つ例外へ写像します。

```fsharp
/// 応答が成功ではなかった時の、URLとステータスコードと応答の本文。
exception RequestError of url: Uri * status: int * body: string with
    override this.Message =
        // 認証情報とクエリには秘密情報が入りうるので、メッセージには出さない。
        let shown =
            UriComponents.Scheme
            ||| UriComponents.Host
            ||| UriComponents.Port
            ||| UriComponents.Path

        let url = this.url.GetComponents(shown, UriFormat.UriEscaped)
        $"HTTP %d{this.status}で失敗しました: %s{url}\n%s{this.body}"
```

- 失敗の理由が本文に入るAPIでは、ステータスを確かめる前に本文を読んで、例外へ持たせます。
  本文が要らなければ、ステータスだけを持たせます。
  本文が大きくなりうるAPIでは、メッセージへ入れる本文を先頭の一部に切り詰めます。
- 例外のメッセージはログやCIの出力へ流れるので、秘密情報を入れません。
  APIキーのような秘密情報は、クエリではなくヘッダで渡します。
  メッセージに出すURLからは、上の例のように`user:password@`の認証情報とクエリを除きます。
  Webhookのようにトークンをパスへ入れるAPIでは、URLの代わりにエンドポイントの名前を出します。
  例外の欄の`url`には元のURLが残るので、欄をそのまま表示したりログへ分解して出したりしません。
- 接続の拒否や名前解決の失敗や打ち切りのように、応答そのものが得られなかった失敗は、
  ステータスとは別のものとして表します。
- `EnsureSuccessStatusCode`や`GetFromJsonAsync`は、
  失敗の本文と分類を捨ててよい所でだけ使います。
- 取得に使うライブラリが失敗をどう表すのかを確かめます。
  接続に失敗しても、例外もエラーのステータスも出さずに、空の結果を返すライブラリがあります。
  その場合は、空の結果を取得の失敗へ写像します。
- あるステータスを未登録の印として扱うような、特定のAPIに固有の読み方は、
  そのAPIを呼ぶ関数に閉じ込めます。
  想定していないステータスは、その読み方に含めずに失敗にします。

スキームの検査のように、やり直しても結果が変わらない検査は、やり直しの外で1回だけ行います。
検査が何を保証して何を保証しないのかを、コメントに書きます。
最初の要求のスキームを検査しても、リダイレクトの先のスキームは、
取得に使うライブラリの構成が決めています。

## 打ち切りは試行ごとと全体を区別する

Pollyのパイプラインは、先に足した戦略が外側になります。
やり直しの後に打ち切りを足すと、打ち切りは試行ごとに掛かります。
順序を逆にすると、やり直しを含む全体が1回の打ち切りで止まります。

```fsharp
/// 時間を置けば成功しうる失敗かどうか。
let private isTransient (error: exn) : bool =
    match error with
    | RequestError(_, status, _) -> status = 408 || status = 429 || 500 <= status
    | :? HttpRequestException
    | :? TimeoutRejectedException -> true
    | _ -> false

/// 一時的な失敗を、delaysを前から順に待ちながらやり直すパイプライン。
/// delaysの長さがやり直す回数の上限になる。1回の試行はattemptTimeoutで打ち切る。
let retryPipeline (attemptTimeout: TimeSpan) (delays: TimeSpan list) : ResiliencePipeline =
    let builder = ResiliencePipelineBuilder()

    // Pollyのやり直しは1回以上を求めるので、delaysが空ならやり直しを足さない。
    match Array.ofList delays with
    | [||] -> ()
    | delays ->
        builder.AddRetry(
            RetryStrategyOptions(
                ShouldHandle =
                    (fun arguments -> ValueTask<bool>(isTransient arguments.Outcome.Exception)),
                MaxRetryAttempts = delays.Length,
                DelayGenerator =
                    fun arguments ->
                        ValueTask<Nullable<TimeSpan>>(Nullable delays[arguments.AttemptNumber])
            )
        )
        |> ignore

    builder.AddTimeout(attemptTimeout).Build()

/// GETして本文を読む。
let getText (pipeline: ResiliencePipeline) (client: HttpClient) (url: Uri) : Task<string> =
    pipeline
        .ExecuteAsync(fun (token: CancellationToken) ->
            ValueTask<string>(
                task {
                    use! response = client.GetAsync(url, token)
                    let! body = response.Content.ReadAsStringAsync token

                    if not response.IsSuccessStatusCode then
                        raise (RequestError(url, int response.StatusCode, body))

                    return body
                }
            ))
        .AsTask()
```

- パイプラインが渡す`CancellationToken`を、`GetAsync`などへ渡します。
  渡さないと、打ち切りの時間が過ぎても処理は止まりません。
- `HttpClient.Timeout`はクライアントの単位の設定で、既定は100秒です。
  接続が確立しない相手には1回の試行がそこまで止まるので、試行ごとの打ち切りを別に置きます。
- `HttpClient.Timeout`は、試行ごとの打ち切りより長くしておきます。
  短いと、試行ごとの打ち切りより先に`HttpClient`が`TaskCanceledException`を送出します。
  上の`isTransient`はこれを一時的な失敗として扱わないので、やり直されずに失敗します。
  生成を待つAPIのように長い応答を待つ用途では、両方を延ばします。
- 待ち時間は設定として受け取ります。テストから0を渡せるようにするためです。

## `HttpClient`は使い回して応答は破棄する

`HttpClient`は要求ごとに作らず、呼び出し側が`use`で持って、取得の関数へ渡します。
接続が使い回されます。
認証やUser-Agentを持たせる場合は、それらを設定したクライアントを作る関数を1つ置きます。

応答は、本文を読まない場合でも`use!`で受けて破棄します。
接続をすぐにプールへ返すためです。

プロセスが長く生きる場合は、
`SocketsHttpHandler`の`PooledConnectionLifetime`で接続の寿命を限るか、
`IHttpClientFactory`を使って、DNSの変更を拾えるようにします。
すぐに終わるコマンドでは要りません。
詳しくは[HttpClient の使用に関するガイドライン](https://learn.microsoft.com/ja-jp/dotnet/fundamentals/networking/http/httpclient-guidelines)にあります。

## ベースURLは入口で形を固定する

`Uri(baseUri, relative)`は、相対参照をブラウザと同じ規則で解決します。

- `http://host/app/`へ`/api/items`を繋ぐと`http://host/api/items`になり、ベースURLのパスが捨てられます。
- `http://host/app`へ`api/items`を繋ぐと`http://host/api/items`になり、最後の区切りが置き換えられます。
- `http://host/app/`へ`api/items`を繋ぐと`http://host/app/api/items`になります。

リバースプロキシの配下に置いたサービスのように、ベースURLがパスを持つことがあります。
ベースURLの末尾を`/`で終わる形に固定して、`/`で始まらない相対参照を繋ぎます。

```fsharp
/// ベースURLへ相対参照を繋ぐ。ベースURLがパスを持つ場合にも、そのパスを保つ。
let endpoint (baseUri: Uri) (relative: string) : Uri =
    let builder = UriBuilder baseUri

    if not (builder.Path.EndsWith '/') then
        builder.Path <- builder.Path + "/"

    Uri(builder.Uri, relative)
```

ベースURLの形を固定する処理は、URLを持つモジュールの入口に置いて、繋ぎ方と対にします。
クエリの値は`Uri.EscapeDataString`でエスケープします。

## ページングは最後まで辿る

一覧のAPIは、既定の件数までしか返さないことがあります。
最初のページだけを見ると、登録済みのものを未登録と取り違えます。

次に取るページは前のページの結果で決まるので、
ループや再帰ではなく、状態から次の要素と次の状態を作る`TaskSeq.unfoldAsync`で書きます。
パッケージは[FSharp.Control.TaskSeq](https://github.com/fsprojects/FSharp.Control.TaskSeq)です。

```fsharp
/// 一覧のAPIの応答の1ページ。
type Page<'Item> = { Items: 'Item list; Total: int }

/// 一覧のAPIを最後のページまで辿って、全ての項目を集める。
let getAllItems (getPage: int -> Task<Page<'Item>>) : Task<'Item list> =
    task {
        // 状態は、次に取るページの番号と、それまでに集めた件数。取り終えたらNoneにする。
        let! pages =
            Some(1, 0)
            |> TaskSeq.unfoldAsync (fun state ->
                task {
                    match state with
                    | None -> return None
                    | Some(page, collected) ->
                        let! response = getPage page
                        let collected = collected + List.length response.Items

                        // 進まないページを延々と辿らないように、空のページが返った時にも止める。
                        let finished =
                            List.isEmpty response.Items || response.Total <= collected

                        let next = if finished then None else Some(page + 1, collected)
                        return Some(response.Items, next)
                })
            |> TaskSeq.toListAsync

        // ページごとの一覧を、最後に1回だけ繋ぐ。
        return List.concat pages
    }
```

総件数に達したことと、空のページが返ったことの、両方を終わりの条件にします。
集めた件数は状態として持ち回って、ページごとに数え直しません。

## テスト

実際の時間を待たずに、届いた要求の数を数えます。

- 503の後に200を返すモックへ0の待ち時間で取得して、要求が2回届いたことを確かめます。
- 503を返し続けるモックへ取得して、やり直しが尽きてドメインの例外になることを確かめます。
- 404のようにやり直さないステータスでは、要求が1回だけ届くことを確かめます。
- パスを持つベースURLを渡して、そのパスが保たれることを確かめます。
