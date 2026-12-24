---
name: structured-exceptions
description: Represent exceptional failures in F# as `exception` declarations with named fields that carry data only, return Option or Result for failures expected to happen often, and build the user-facing text for every exception in one function at the top-level entry point instead of overriding Message. Use when writing or reviewing F# code that declares, raises, catches, or wraps exceptions, chooses between an exception and Option or Result, reports failures to the user from the entry point, or returns an empty result when parsing found nothing.
user-invocable: false
---

# 失敗は名前付きフィールドの例外で表し、文面は最上位で整形する

F#で例外的な失敗を表すときは、
`failwith`の文字列ではなく、名前付きフィールドを持つ`exception`として宣言してください。
例外にはどの対象で何が起きたのかというデータだけを持たせて、
利用者に見せる文面は最上位の入口の1箇所で組み立てます。

`failwith`の文字列は、捕捉する側が中身で分岐できず、
テストは文面の一致でしか確かめられません。
名前付きフィールドの例外は、パターンマッチで取り出せて、フィールドごと等価比較できます。

## 例外で止めるか値で返すか

頻繁に起きると予測できる失敗は、`Option`や`Result`で返します。
例外的な事象だけを、例外で止めます。

- 探したものが無い、利用者の入力が形に合わないというように、
  呼び出し側が必ず分岐して処理する失敗は、戻り値の型に出します。
  型に出ていれば、呼び出し側は分岐を書き忘れられません。
- 続けると生成物を壊す場合や、誤った結果を正常なものとして出してしまう場合は、例外で止めます。
  その場で直せる呼び出し側がいないので、途中の関数に`Result`を持ち回らせても、
  最上位まで運ぶだけになります。
- 変換の関数が失敗の内訳を`Result`で返して、
  出どころを知っている呼び出し側が例外にして送出する形もあります。
  [fsharp-tasuke:pure-core-io-shell](../pure-core-io-shell/SKILL.md)にあります。

### 1件も読み取れなかった時に空を返さない

読み取った結果が空のまま進むと、既存のデータを空で上書きする経路や、
違反が1件も無いという誤った検査の結果になる経路では、
空の結果を返さずに例外で止めます。
読み取る相手の形が変わると、失敗ではなく0件として現れるためです。

```fsharp
/// 一覧のページから項目を1件も読み取れなかった時の、ページの名前。
/// 空の一覧のまま進むと、既存の一覧を空で上書きするので止める。
exception EntriesNotFound of page: string

/// 1行に1項目を書いた一覧のページから項目を読み取る。空行と`#`で始まる行は飛ばす。
/// 1件も読み取れなければEntriesNotFoundを送出する。
let parseEntries (page: string) (text: string) : string list =
    let entries =
        text.Split '\n'
        |> Array.map _.Trim()
        |> Array.filter (fun line -> line <> "" && not (line.StartsWith '#'))
        |> List.ofArray

    if List.isEmpty entries then
        raise (EntriesNotFound page)

    entries
```

空の入力が正常にありうる経路には入れません。
正常な空の入力で止まるようになります。

## 例外を分ける粒度

例外は、送出するモジュールに宣言します。
分けるのは、以下のどれかが違う時だけです。

- 捕捉する側の分岐。
- 利用者に見せる文面。
- 利用者が次に取る行動。

どれも同じ失敗は1つの例外にまとめて、違いはフィールドで表します。
細かく分けるほど、最上位の整形に足す分岐が増えて、漏れやすくなります。

直す側が一度に全件を見られる失敗は、最初の1件で止めずに、一覧をフィールドに持たせます。
実在しない名前への参照の検査なら、全てのファイルを調べてから、
ファイルごとの名前の一覧を持つ1つの例外を送出します。

```fsharp
/// 実在しない名前を参照していた時の、参照元のファイルごとの名前の一覧。
exception UnknownReferences of failures: (IAbsoluteFilePath * string list) list
```

## 文面は最上位の1つの関数で組み立てる

例外の`Message`は上書きしません。
利用者に見せる文面は、説明も次に取る行動の案内も、
最上位の入口が使う1つの関数で例外ごとに組み立てます。

文面が1箇所に並ぶので、言い回しと案内のしかたを揃えられます。
例外を送出するモジュールは、利用者にどう見せるのかを知らずに済みます。

```fsharp
module MyApp.FailureReport

/// 例外がフィールドに持つ原因。原因をフィールドに持たせてもInnerExceptionには入らないので、フィールドを調べる。
let private fieldCause (error: exn) : exn option =
    if FSharpType.IsExceptionRepresentation(error.GetType(), true) then
        FSharpValue.GetExceptionFields(error, true) |> Array.tryPick tryUnbox<exn>
    else
        None

/// 失敗と、その原因を外側から順に並べたもの。
let causeChain (error: exn) : exn list =
    Some error
    |> List.unfold (Option.map (fun current -> current, fieldCause current))

/// 1つの失敗の文面。原因を持つ失敗では、原因を除いた自分の分だけを返す。想定していない失敗ならNone。
let private describeOne (error: exn) : string option =
    match error with
    | Build.BuildFailed(target = target) -> Some target
    | Cache.CacheMissing(path = path) -> Some $"%s{path.PathDisplay}がありません。`my-app fetch`で取得してください。"
    | Index.EntriesNotFound(page = page) -> Some $"%s{page}から項目を1件も読み取れませんでした。ページの形が変わっていないかを確かめてください。"
    | Link.UnknownReferences(failures = failures) ->
        failures
        |> List.map (fun (path, names) ->
            let joined = String.concat ", " names
            $"%s{path.PathDisplay}: 実在しない名前を参照しています: %s{joined}")
        |> String.concat "\n"
        |> Some
    | :? HttpRequestException as requestError -> Some $"通信に失敗しました: %s{requestError.Message}"
    | _ -> None

/// 利用者に見せる失敗の文面。想定していない失敗が原因に含まれていればNone。
let describe (error: exn) : string option =
    let parts = causeChain error |> List.map describeOne

    if List.forall Option.isSome parts then
        // 原因の文面が複数行でも、どの行までが原因なのかが分かるように、改行してつなぐ。
        Some(parts |> List.choose id |> String.concat ":\n")
    else
        None
```

```fsharp
[<EntryPoint>]
let main argv =
    try
        run argv
    with error ->
        match FailureReport.describe error with
        | Some message ->
            eprintfn $"%s{message}"
            1
        | None ->
            // 想定していない失敗は、原因を追えるようにスタックトレースごと出す。
            // 包んだ例外の表示には原因のスタックトレースが含まれないので、原因も出す。
            FailureReport.causeChain error |> List.iter (fun cause -> eprintfn $"%O{cause}")
            1
```

- 入口やサブコマンドが複数あっても、整形の関数は1つを共有します。
  入口ごとに`with`の分岐を並べると、片方にだけ足した例外がもう片方で漏れます。
- 原因の例外をフィールドに持つ例外を送出しても、`InnerException`は設定されません。
  `causeChain`が例外のフィールドから原因を外側から順に辿って、整形が1つずつ文面にします。
  原因を持つ例外が入れ子になっていても、同じ形で文面になります。
- 原因は、整形の`match`の分岐からは取り出しません。
  分岐を書き忘れた例外の先で連なりが途切れて、原因の文面もスタックトレースも出なくなります。
  フィールドから辿れば、分岐を書き忘れた例外があっても、原因までスタックトレースが出ます。
- 入口で`Task`を待つ時は、`Wait`や`Result`ではなく`GetAwaiter().GetResult()`で待ちます。
  `Wait`や`Result`は失敗を`AggregateException`で包むので、想定した失敗までスタックトレースで出ます。
- 原因の連なりに文面にできない例外が1つでもあれば、全体を`None`にします。
  原因の`Message`で埋めて1行にすると、
  処理の中のバグを包んだ時に、スタックトレースを出さずに終わってしまいます。
- 想定していない例外は`None`にして、入口がスタックトレースごと出します。
  想定していない例外はバグなので、理由の1行だけにすると原因を追えなくなります。
- 標準ライブラリや他のライブラリの例外でも、最上位まで届くと分かっているものは、整形に分岐を足します。
  通信の切断による`HttpRequestException`や、利用者のファイルの誤りによる`JsonException`はバグではないので、
  スタックトレースではなく、何が起きたのかを見せます。
- 整形のモジュールに`Failure`という名前は付けません。
  FSharp.Coreの`Failure`に隠されて、`Failure.describe`と書いても解決されません。
- コマンドライン引数の誤りの`ArguParseException`は、この整形より先に受けます。
  [fsharp-tasuke:cli-argument](../cli-argument/SKILL.md)にあります。

### 整形に漏れた例外に備える

`exception`は後から幾らでも宣言できる開いた型なので、
`match`に分岐を書き忘れても、コンパイラは警告しません。
整形に漏れた例外は、スタックトレースと既定の`Message`で出ます。
既定の`Message`は`EntriesNotFound "一覧"`のように、
例外の名前とフィールドの値を並べただけのもので、説明も次に取る行動も載りません。
フィールドを持たない例外では、例外の名前だけになります。

漏れは、テストで止めます。
最上位まで届く例外の見本と文面の表を持って、
アセンブリに公開で宣言された例外が全て表に載っていることを確かめます。

```fsharp
let private cache = fakeFile "cache/index.json"

/// 最上位まで届く例外の見本と、利用者に見せる文面。
let private samples: (exn * string) list =
    [ Cache.CacheMissing cache, $"%s{cache.PathDisplay}がありません。`my-app fetch`で取得してください。"
      Index.EntriesNotFound "一覧", "一覧から項目を1件も読み取れませんでした。ページの形が変わっていないかを確かめてください。"
      Link.UnknownReferences [ cache, [ "a"; "b" ] ], $"%s{cache.PathDisplay}: 実在しない名前を参照しています: a, b"
      Build.BuildFailed("全体", Build.BuildFailed("目次", Index.EntriesNotFound "一覧")),
      "全体:\n目次:\n一覧から項目を1件も読み取れませんでした。ページの形が変わっていないかを確かめてください。"
      HttpRequestException "接続を拒否されました", "通信に失敗しました: 接続を拒否されました" ]

[<Fact>]
let ``見本の例外は決めた文面になる`` () =
    Assert.Equal<string option list>(
        samples |> List.map (fun (_, expected) -> Some expected),
        samples |> List.map (fun (error, _) -> FailureReport.describe error)
    )

[<Fact>]
let ``想定していない原因を持つ例外は文面にしない`` () =
    Assert.Equal(None, FailureReport.describe (Build.BuildFailed("目次", NullReferenceException())))

[<Fact>]
let ``公開の例外は全て見本を持つ`` () =
    let declared =
        typeof<Cache.CacheMissing>.Assembly.GetTypes()
        // privateの例外はモジュールの外へ出ないので除く。internalの例外も除かれる。
        |> Array.filter (fun declaredType ->
            declaredType.IsVisible && FSharpType.IsExceptionRepresentation declaredType)
        |> Array.map _.FullName
        |> Set.ofArray

    let covered =
        samples |> List.map (fun (error, _) -> error.GetType().FullName) |> Set.ofList

    // 見本にはライブラリの例外も載るので、宣言した例外が全て含まれることだけを確かめる。
    Assert.Empty(declared - covered)
```

例外を宣言して見本を足し忘れると、見本を持つことを確かめるテストが落ちます。
見本を足しても、整形に分岐を足していなければ、文面を確かめるテストが落ちます。
ライブラリの例外は足し忘れを検出できないので、整形に分岐を足す時に見本も足します。
`fakeFile`は[fsharp-tasuke:typed-path](../typed-path/SKILL.md)の[test.md](../typed-path/test.md)にあります。

見本を持つことを確かめるテストが調べる範囲には、以下の限りがあります。

- `IsVisible`は、`internal`の例外と、`internal`のモジュールの中の例外も除きます。
  既定のコンパイルでは、`private`の例外と`internal`の例外をリフレクションで区別できません。
  最上位まで届く例外は、`internal`にせずに公開のまま宣言します。
- 調べるのは、`Cache.CacheMissing`を宣言したアセンブリだけです。
  例外を複数のプロジェクトで宣言している時は、それぞれのアセンブリの型を全て並べて調べます。

### `Message`を上書きする場合

以下の場合は、例外の側で`Message`を上書きします。

- 秘密情報が入りうる値をフィールドに持つ場合です。
  既定の`Message`はフィールドの値をそのまま出すので、整形に漏れた時やログへ流れた時に漏れます。
  認証情報やクエリを含みうるURLを持つ例外は、
  [fsharp-tasuke:http-client-retry](../http-client-retry/SKILL.md)のように、伏せた形の`Message`を持たせます。
  最上位の整形でも、このフィールドをそのまま文面に入れません。
  伏せた`Message`を使うか、同じように伏せてから入れます。
- 原因の例外を`exn`のフィールドに持つ場合です。
  既定の`Message`は、原因が上書きした`Message`を使わずに、原因のフィールドの値まで並べます。
  原因の側だけで伏せていても、包んだ例外の`Message`から秘密情報が漏れます。
  包む例外の`Message`は、原因の`Message`から組み立てます。
- ライブラリとして配っていて、最上位の入口を自分で持たない場合です。
  受け取る側が整形してくれるとは限りません。

```fsharp
/// 一括の生成で1件が失敗した時の、対象の名前と原因。
exception BuildFailed of target: string * cause: exn with
    // 既定のMessageは原因のフィールドの値まで並べるので、原因のMessageから組み立てる。
    override this.Message = $"%s{this.target}: %s{this.cause.Message}"
```

`Message`を上書きしても、`%A`での表示やフィールドを分解して出すログには、フィールドの値がそのまま出ます。
捕捉する側が元の値を使わないなら、例外を作る時点で伏せた形にしてからフィールドへ入れます。
フィールドに秘密情報が無ければ、どう包まれてどう表示されても漏れません。

## フィールドに持たせる値

- 全てのフィールドに名前を付けます。
  パターンマッチで名前を指定して、要るフィールドだけを取り出せます。
  フィールドを足しても、それを使わないパターンは直さずに済みます。
- ファイルやURLのような識別子は、`IAbsoluteFilePath`や`Uri`のように型のある形で持ちます。
  表示のための文字列へ整形するのは、最上位の整形の側です。
- 自由文の文字列をフィールドにしてよいのは、表示する以外に使い道が無く、
  捕捉する側が分岐にも使わない場合だけです。
  パーサが返したエラーの説明がこれに当たります。
  自前の判定の結果を自由文にすると、捕捉する側が中身で分岐できず、
  テストの等価比較が文面の変更で壊れます。
- 秘密の値は持たせません。
  環境変数の値が形に合わない時は、値ではなく変数の名前を持たせます。
- 標準ライブラリや他のライブラリの例外は、包み直さずにそのまま届かせます。
  `HttpRequestException`や`JsonException`を自前の例外で包むと、
  元の型で捕捉していた所が素通りします。
  包むのは、どの対象で失敗したのかという出どころを添える時だけです。
  元の例外は`exn`のフィールドとして残します。
  外部の入力の誤りだと分かっていてスタックトレースが要らなければ、説明の文字列だけを持たせて構いません。
- 引数が契約に反しているというような呼び出し側のバグは、
  自前の例外ではなく`invalidArg`で`ArgumentException`にします。
  自前の例外は、外部の入力や環境の異常に使います。

## モジュールの中だけで使う例外は`private`にする

深い所から読み取りを打ち切るような、モジュールの内部の制御に使う例外は、
`private`で宣言して、同じモジュールの中で捕捉して値へ落とします。

```fsharp
/// 節を専用の形として読めなかった時の理由。モジュールの外へは出さない。
exception private Unreadable of reason: string

/// 節を専用の形として読む。読めなければNone。
let tryReadSection (text: string) : Section option =
    try
        Some(readSection text)
    with Unreadable _ ->
        None
```

外へ出すと、最上位の整形が知らない例外が増えます。

## 送出の条件を書く場所

- 例外の宣言のドキュメントコメントには、いつ起きるのかと、フィールドの意味を書きます。
  続けられそうに見える所で止める例外には、なぜ止めるのかも書きます。
- 関数のドキュメントコメントに送出の条件を書くのは、
  モジュールの外から呼ばれる入口で、呼び出し側が知らないと困る場合です。
  F#の型シグネチャには例外が現れないので、入口では書かないと伝わりません。
- 内部の関数の全てには書きません。
  宣言の側と二重になって、片方だけが古くなります。

## 送出をテストする

送出されることは、型だけではなくフィールドごと確かめます。
F#の例外はフィールドが等しければ等しいので、期待する例外の値と比べられます。

```fsharp
[<Fact>]
let ``項目が1件も無い一覧は読み取りを止める`` () =
    let error =
        Assert.Throws<Index.EntriesNotFound>(fun () -> Index.parseEntries "一覧" "# 見出しだけ" |> ignore)

    Assert.Equal(Index.EntriesNotFound "一覧", error)
```
