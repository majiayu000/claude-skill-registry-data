---
name: external-process
description: Launch external commands in F# with CliWrap, passing arguments as a list without going through a shell, deciding how a non-zero exit code is reported, and bounding the wait with a cancellation token, instead of hand-writing System.Diagnostics.Process. Use when writing or reviewing F# code that starts another program, captures its output, or pipes data into it.
user-invocable: false
---

# 外部のコマンドはCliWrapで起動する

F#のプログラムから外部のコマンドを起動するときは、
`System.Diagnostics.Process`を手で組み立てずに、
[CliWrap](https://github.com/Tyrrrz/CliWrap)で起動してください。

`Process`を手で扱うと、以下を起動する箇所ごとに書くことになり、どれかが抜けます。

- 標準出力と標準エラー出力を、両方とも並行して読み切ること。
  片方だけを最後まで読んでから他方を読むと、
  コマンドが他方へ多く書いた時にパイプが詰まって、互いに待ったまま止まります。
- 終了コードを確かめること。
  確かめなければ、失敗したコマンドの空の出力を成功の結果として使ってしまいます。
- 待つのを打ち切った時に、起動したプロセスを終了させること。

CliWrapはこれらを引き受けます。

CliWrapがまだ依存関係に無いことは、`Process`で済ませる理由にしません。
fsprojの`PackageReference`に追加してください。

ファイルの操作やHTTPの取得のように.NETのライブラリで済む処理のために、
`cp`や`curl`のようなコマンドを起動することはしません。
HTTPの取得は[fsharp-tasuke:http-client-retry](../http-client-retry/SKILL.md)に従います。

## 引数はリストで渡す

引数は`WithArguments`へ文字列のリストで渡します。
リストの要素がそのまま1つずつの引数になり、
空白も`$()`も`;`も`*`も、解釈されずに文字のまま渡ります。

文字列1つを取る`WithArguments`は使いません。
エスケープを済ませたコマンドラインの文字列として扱われるので、空白で引数が分かれます。

`sh -c`のようなシェルも挟みません。
シェルを挟むと、引数がシェルの文法として解釈されます。
ファイル名や利用者の入力が混ざると、意図しないコマンドが実行されます。
コマンド同士を繋いだり入出力を差し替えたりするのは、
後述のCliWrapのパイプで書きます。

## リストで渡しても防げないこと

リストで渡して防げるのは、シェルによる解釈だけです。
`-`で始まる値は、起動先のコマンドがオプションとして解釈します。
`run "git" [ "fetch"; remote ]`の`remote`を外から決められると、
コマンドを実行させるオプションを渡せます。
ファイル名や利用者の入力のような外から来た値を引数に置くときは、以下のどちらかにします。

- 起動先が対応していれば、値の前に`--`を置いて、後ろをオプションとして読ませない。
- 対応していなければ、`-`で始まる値を起動する前に拒む。
  パスなら、絶対パスにするか`./`を前に付ける。

秘密の値は、引数で渡しません。
引数は同じマシンの他の利用者からプロセスの一覧で見えて、後述の通りCliWrapの例外にも入ります。
`WithStandardInputPipe`か`WithEnvironmentVariables`で渡します。

## 起動して結果を受ける

```fsharp
open System
open System.Threading
open System.Threading.Tasks
open CliWrap
open CliWrap.Buffered

/// 外部のコマンドが0以外で終了した時の、コマンドの名前と終了コードと標準エラー出力。
exception CommandFailed of command: string * exitCode: int * stderr: string

/// 外部のコマンドが打ち切り時間までに終了しなかった時の、コマンドの名前と打ち切り時間。
exception CommandTimedOut of command: string * timeout: TimeSpan

/// コマンドの完了をこれ以上待たない打ち切り時間。
/// 通常は数秒で終わるコマンドなので、応答が無くなったと判断できる長さにする。
let private timeout: TimeSpan = TimeSpan.FromMinutes 1.

/// コマンドを起動して、標準出力を返す。
/// 0以外で終了したらCommandFailedを、打ち切り時間を超えたらCommandTimedOutを送出する。
/// コマンドが見つからない時は、起動しようとしたパスをメッセージに持つWin32Exceptionがそのまま届く。
let run (command: string) (arguments: string list) : Task<string> =
    task {
        use cancellation = new CancellationTokenSource(timeout)

        try
            let! result =
                Cli
                    .Wrap(command)
                    .WithArguments(arguments)
                    // 終了コードはCommandFailedとして自分で報告するので、CliWrapの検査は使わない。
                    .WithValidation(CommandResultValidation.None)
                    .ExecuteBufferedAsync(cancellation.Token)

            if result.ExitCode = 0 then
                return result.StandardOutput
            else
                return raise (CommandFailed(command, result.ExitCode, result.StandardError))
        // 打ち切ったプロセスはCliWrapが終了させる。
        with :? OperationCanceledException ->
            return raise (CommandTimedOut(command, timeout))
    }
```

`ExecuteBufferedAsync`の戻り値は、`task`の中で`let!`でそのまま待てます。

作業ディレクトリは`WithWorkingDirectory`で、
足す環境変数は`WithEnvironmentVariables(fun builder -> builder.Set("NAME", "value") |> ignore)`で渡します。
コマンドの動作がカレントディレクトリで変わるなら、
プログラムがどこから起動されても同じ結果になるように、作業ディレクトリを明示します。

## 名前だけを渡すとカレントディレクトリからも探される

`Wrap`へ`git`のような名前だけを渡すと、
`PATH`より先に、プログラムのカレントディレクトリにある同じ名前のファイルが起動されます。
`PATH`だけを探すシェルとは違います。
`WithWorkingDirectory`を指定しても、探す場所はプログラムのカレントディレクトリのままです。

取得したばかりのリポジトリの中のように、中身を信頼できないディレクトリで動くプログラムでは、
名前だけを渡しません。
そこに置かれた同じ名前のファイルが、利用者の権限で実行されるためです。
`PATH`の絶対パスの要素から自分で探して、見つけた絶対パスの`PathExport`を`Wrap`へ渡します。
`Paths.parseRelativeFile`は[fsharp-tasuke:typed-path](../typed-path/SKILL.md)にあります。

```fsharp
open System.IO
open Singulink.IO

/// 起動できるファイルがあるか。
/// Windows以外では、実行権限が1つも付いていないファイルを除く。
let private isExecutable (path: IAbsoluteFilePath) : bool =
    let anyExecute =
        UnixFileMode.UserExecute
        ||| UnixFileMode.GroupExecute
        ||| UnixFileMode.OtherExecute

    path.Exists
    && (OperatingSystem.IsWindows()
        || (File.GetUnixFileMode path.PathExport &&& anyExecute) <> UnixFileMode.None)

/// PATHの絶対パスの要素からコマンドを探して、最初に見つかった起動できるファイルの絶対パスを返す。
/// commandには、拡張子があれば拡張子まで書いたファイルの名前を渡す。
/// 区切り文字を含むcommandは、PATHの要素の外を指せるのでArgumentExceptionにする。
let findInPath (command: string) : IAbsoluteFilePath option =
    if command <> Path.GetFileName command then
        invalidArg (nameof command) $"コマンドの名前だけを渡してください: %s{command}"

    let file = Paths.parseRelativeFile command

    Environment.GetEnvironmentVariable "PATH"
    |> Option.ofObj
    |> Option.map _.Split(Path.PathSeparator, StringSplitOptions.RemoveEmptyEntries)
    |> Option.defaultValue [||]
    // 相対パスの要素はカレントディレクトリから解決されるので、探す場所に含めない。
    |> Seq.filter Path.IsPathFullyQualified
    // PATHは利用者の環境が決める値なので、プログラムの中のパスとは違って名前の検査をしないPathOptions.Noneで読む。
    // 読めない要素も、実行できないファイルと同じように飛ばして次の要素を探す。
    // `//`のような表記の揺れで読み込みに失敗しないように、正規化してから読む。
    |> Seq.choose (fun directory ->
        match DirectoryPath.TryParseAbsolute(Path.GetFullPath directory, PathOptions.None) with
        | true, parsed -> Some(parsed + file)
        | false, _ -> None)
    // 実行できないファイルは、名前だけを渡した時と同じように飛ばして次の要素を探す。
    |> Seq.tryFind isExecutable
```

## 終了コードの扱いを決める

CliWrapは既定で、0以外の終了コードを`CommandExecutionException`として送出します。
`ExecuteBufferedAsync`で起動していれば、メッセージに標準エラー出力が入ります。
失敗をそのまま上へ伝えるだけでよければ、既定のまま使います。

この例外は、起動したコマンドと全ての引数も持ちます。
`ExecuteAsync`ではメッセージに、`ExecuteBufferedAsync`では内側の例外のメッセージに入るので、
例外をそのままログへ出すと引数も出力されます。
秘密の値を引数で渡さないのは、このためでもあります。

以下の場合は`WithValidation(CommandResultValidation.None)`で検査を止めて、
`ExitCode`を自分で確かめます。

- 失敗を、終了コードと標準エラー出力を欄に持つ自前の例外として報告する。
- 差分があることを1で伝えるコマンドのように、0以外の終了コードが正常な結果を表す。

検査を止めたら、`ExitCode`を必ず確かめます。
確かめずに`StandardOutput`だけを使うと、`Process`を手で扱う時と同じ見逃しに戻ります。

終了コードの他は、CliWrapは確かめません。
標準エラー出力に警告が出ていても、0で終了すれば成功です。
出力の形も確かめないので、受け取った文字列は
[fsharp-tasuke:parser-combinator](../parser-combinator/SKILL.md)や
[fsharp-tasuke:json-record](../json-record/SKILL.md)に従って読み、
想定と違う形ならその場で失敗させます。

## 起動の失敗は別の例外で届く

コマンドが見つからない時と、作業ディレクトリが無い時は、
終了コードの検査とは別に`Win32Exception`が送出されます。
検査を止めていても届きます。
メッセージに起動しようとしたパスが入っているので、包み直さずにそのまま届かせて構いません。

`Process`の手書きからCliWrapへ置き換えると、失敗の時に届く例外の型が変わります。
関数のドキュメントコメントに書いた送出の条件と、例外を受けている呼び出し元を、
置き換えと同時に直します。

## 待つ時間を区切る

外部のコマンドは、入力を待ったり通信が止まったりして、終わらないことがあります。
`CancellationToken`を渡して、待つ時間を区切ります。
打ち切るとCliWrapが起動したプロセスを終了させて、`OperationCanceledException`を送出します。

打ち切り時間は、そのコマンドが通常どれだけ掛かるのかから決めて、決めた理由を定数のコメントに書きます。

## 入出力を繋ぐ

出力が少なければ、`ExecuteBufferedAsync`で全体を文字列として受けます。
出力が大きい時や、終わるのを待たずに行ごとに処理したい時は、
`WithStandardOutputPipe`へ`PipeTarget`を渡して、`ExecuteAsync`で起動します。

```fsharp
/// コマンドを起動して、標準出力の行を出た順に渡す。
/// 0以外で終了したらCommandExecutionExceptionを、
/// cancellationTokenで打ち切られたらOperationCanceledExceptionを送出する。
let runLines
    (cancellationToken: CancellationToken)
    (command: string)
    (arguments: string list)
    (handle: string -> unit)
    : Task<unit> =
    task {
        let! _ =
            Cli
                .Wrap(command)
                .WithArguments(arguments)
                .WithStandardOutputPipe(PipeTarget.ToDelegate(fun (line: string) -> handle line))
                .ExecuteAsync(cancellationToken)

        return ()
    }
```

長く動くコマンドは、掛かる時間が呼び出しごとに違います。
打ち切り時間を関数の中に固定せずに、`CancellationToken`を引数で受けて、
待つ時間を呼び出し元に決めさせます。

標準入力へ渡す内容は、`WithStandardInputPipe(PipeSource.FromString text)`で渡します。
一時ファイルへ書いてからシェルのリダイレクトで読ませる必要はありません。

## テスト

以下を、実際に小さなコマンドを起動するテストで固定します。

- 空白や`$()`を含む引数が、そのまま1つの引数として渡ること。
- 外から来た値を引数に置くなら、`-`で始まる値がオプションとして働かないこと。
- 信頼できないディレクトリで動くなら、カレントディレクトリに置いた同じ名前のファイルが起動されないこと。
- 0以外で終了した時に、決めた通りの例外になり、終了コードと標準エラー出力を持つこと。
- 見つからないコマンドを起動した時に届く例外。
- 打ち切り時間を超えた時に、決めた通りの例外になること。
