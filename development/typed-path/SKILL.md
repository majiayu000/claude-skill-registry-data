---
name: typed-path
description: Hold file system paths in F# as Singulink.IO.FileSystem types that distinguish absolute from relative and file from directory, and join them with the typed + operator instead of strings and Path.Combine. Use when writing or reviewing F# code that builds, parses, or passes file system paths.
user-invocable: false
---

# ファイルシステムのパスは型で持つ

F#でファイルシステムのパスを扱うときは、`string`ではなく、
[Singulink.IO.FileSystem](https://github.com/Singulink/Singulink.IO.FileSystem)の型で持ってください。
絶対パスか相対パスか、ファイルかディレクトリかを、
`IAbsoluteDirectoryPath`や`IRelativeFilePath`のような型で区別します。

`string`のパスは、
絶対と相対の区別もファイルとディレクトリの区別も型に出ません。
基準のディレクトリを足し忘れた相対パスや、
ファイルのパスへさらにパスを足す誤りが、実行するまで分かりません。

Singulink.IO.FileSystemがまだ依存関係に無いことは、
`string`で済ませる理由にしません。
fsprojの`PackageReference`に追加してください。

## 結合は`Path.Combine`ではなく型の付いた`+`で書く

`System.IO.Path.Combine`は、
右辺に絶対パスを渡すと左辺を黙って捨てて、右辺を返します。
Singulinkの`+`は`IAbsoluteDirectoryPath + IRelativeFilePath`のように型の合う組だけを受け付けるので、
右辺へ絶対パスを渡す誤りや、ファイルへパスを足す誤りはコンパイルで止まります。

```fsharp
let settingsFile (root: IAbsoluteDirectoryPath) : IAbsoluteFilePath =
    root + Paths.parseRelativeFile "config/settings.json"
```

## 文字列からの読み込みは1つのモジュールに集める

文字列からパスへの読み込みは、1つのモジュールの関数だけを通します。
読み込みのオプションと、どこで絶対パスへ解決するかを揃えるためです。

プログラムの中で組み立てる相対パスは、
`PathOptions.NoNavigation`を付けて`.`と`..`を拒否します。
`..`を許すと、ディレクトリへ相対パスを足した結果がそのディレクトリの外を指せてしまいます。
拒否しておけば、ディレクトリへ相対パスを足した結果は、
パスの文字列の上ではそのディレクトリの外を指さなくなります。
ファイルシステムは見ないので、
途中にシンボリックリンクがあれば実体はディレクトリの外にありえます。
信頼できない入力から作るパスでは、
リンクを解決した後の実体が基準のディレクトリの下にあることを別に確かめます。
`PathOptions.NoUnfriendlyNames`は読み込みの既定のオプションなので、
`NoNavigation`を足すときに既定の検査を落とさないように一緒に指定します。

利用者がコマンドライン引数や環境変数で渡すパスは`..`を含んでよいので、
受け取った所でカレントディレクトリを基準に絶対パスへ解決します。
プログラムの中を流れるのは、
その絶対パスと、`.`と`..`を持たない相対パスだけになります。

```fsharp
module MyApp.Paths

open Singulink.IO

/// 相対パスの読み込みのオプション。既定の検査に`.`と`..`の拒否を足す。
let private relativeOptions: PathOptions =
    PathOptions.NoUnfriendlyNames ||| PathOptions.NoNavigation

/// 相対のファイルパスを読む。
/// 絶対パスや`.`と`..`を含むもの、ディレクトリの形のものはArgumentExceptionになる。
let parseRelativeFile (path: string) : IRelativeFilePath =
    FilePath.ParseRelative(path, relativeOptions)

/// 相対のディレクトリパスを読む。失敗の条件はparseRelativeFileと同じ。
let parseRelativeDirectory (path: string) : IRelativeDirectoryPath =
    DirectoryPath.ParseRelative(path, relativeOptions)

/// 利用者が渡したファイルのパスを絶対パスにする。
/// 相対パスはカレントディレクトリを基準に解決する。
let resolveFile (path: string) : IAbsoluteFilePath =
    match FilePath.Parse path with
    | :? IAbsoluteFilePath as absolute -> absolute
    | :? IRelativeFilePath as relative -> DirectoryPath.GetCurrent() + relative
    | parsed -> invalidArg (nameof path) $"絶対パスとも相対パスとも読めません: %s{parsed.PathDisplay}"

/// 利用者が渡したディレクトリのパスを絶対パスにする。解決のしかたはresolveFileと同じ。
let resolveDirectory (path: string) : IAbsoluteDirectoryPath =
    match DirectoryPath.Parse path with
    | :? IAbsoluteDirectoryPath as absolute -> absolute
    | :? IRelativeDirectoryPath as relative -> DirectoryPath.GetCurrent() + relative
    | parsed -> invalidArg (nameof path) $"絶対パスとも相対パスとも読めません: %s{parsed.PathDisplay}"
```

## 名前が決まったファイルは相対パスの定数にする

`settings.json`のように名前が決まっているファイルやディレクトリは、
文字列の定数ではなく、相対パスの定数として1つのモジュールに置きます。
使う側は`project + ProjectFile.settings`のように、ディレクトリへ足すだけになります。
文字列の定数にすると、足す所で`Path.Combine`や文字列の連結へ戻りやすくなります。

```fsharp
module MyApp.ProjectFile

open Singulink.IO

/// 設定のファイル。プロジェクトのディレクトリからの相対。
let settings: IRelativeFilePath = Paths.parseRelativeFile "settings.json"

/// 生成物を置くディレクトリ。プロジェクトのディレクトリからの相対。
let outputDirectory: IRelativeDirectoryPath = Paths.parseRelativeDirectory "dist"
```

## 相対で書いて絶対で使うものは型引数で区別する

マニフェストや設定のように、対象をルートからの相対パスで書いておいて、
実行する時にルートを足してから使うものは、パスの種類を型引数に取る型にします。

```fsharp
/// 書き出す対象。パスの種類を型引数に取る。
type Job<'Directory, 'File> =
    { Name: string
      Template: 'Directory
      Output: 'File }

/// 対象のパスを、ルートからの相対として解決する。
let resolveJob
    (root: IAbsoluteDirectoryPath)
    (job: Job<IRelativeDirectoryPath, IRelativeFilePath>)
    : Job<IAbsoluteDirectoryPath, IAbsoluteFilePath> =
    { Name = job.Name
      Template = root + job.Template
      Output = root + job.Output }
```

書き出す関数は`Job<IAbsoluteDirectoryPath, IAbsoluteFilePath>`だけを受け取るようにします。
ルートを足し忘れた対象を書き出しへ渡すと、型が合わずにコンパイルが止まります。

相対と絶対の両方の形を持つものにだけ使います。
片方の形しか持たない型へ型引数を足しても、区別するものがありません。
判別共用体で表す対象については、
[fsharp-tasuke:closed-variant](../closed-variant/SKILL.md)にあります。

## 外部の入力は相対パスとして読めたものだけを受け付ける

文書の中のリンクのように外部から来た相対パスを、
あるディレクトリの下のファイルとして解決するときは、
`parseRelativeFile`で読めたものだけを受け付けます。
`.`と`..`を持たない相対パスとして読めれば、
ディレクトリへ足した結果は、パスの文字列の上ではそのディレクトリの下に収まります。
解決した後のパスを前方一致で調べて、ディレクトリの外を弾く処理は書きません。

保証されるのはパスの文字列の上のことだけです。
ディレクトリの中にシンボリックリンクを置かれると、実体はディレクトリの外にありえます。
信頼できない入力では、読み込みの節に書いた通り、
リンクを解決した後の実体がディレクトリの下にあることを別に確かめます。

```fsharp
/// 文書の中のリンクが、文書のディレクトリの下のファイルを指していない時の、リンクと理由。
exception LinkOutside of target: string * reason: string

/// 文書からリンクされたファイルを、文書のディレクトリの下のパスへ解決する。
let resolveLink (directory: IAbsoluteDirectoryPath) (target: string) : IAbsoluteFilePath =
    let relative =
        try
            Paths.parseRelativeFile target
        with :? ArgumentException as error ->
            raise (LinkOutside(target, error.Message))

    directory + relative
```

- 読めなかった時の`ArgumentException`は、
  どの入力のどこが誤りなのかを添えた失敗へ変換します。
- `../outside.md`と`/etc/passwd`に加えて、
  `sub/../data.md`のように畳めばディレクトリの中へ戻る書き方も読めません。
  受け付けなくてよいのかを、入力の出どころごとに決めます。
- `./data.md`も読めません。
  表記の揺れとして受け付けるなら、読み込みの前に先頭の`./`を落とします。

## 文字列へ戻すとき

.NETのファイル操作のAPIへ渡すときは、
絶対パスの`PathExport`を使います。
人に見せるメッセージには`PathDisplay`を使います。
`PathDisplay`は表示のための値で、ファイルシステムへのアクセスには使いません。

```fsharp
let content = File.ReadAllText settings.PathExport
printfn $"%s{settings.PathDisplay}を読みました"
```

ディレクトリのパスの`PathExport`と`PathDisplay`は、末尾に区切り文字が付きます。
文字列へ戻した値を連結したり比較したりせずに、
結合も比較も型の付いたパスのまま行います。

## ファイルの操作は型の付いたパスを受け取るモジュールへ分ける

ファイルの中身の読み書きとディレクトリの中の列挙は、
文字列からの読み込みを持つモジュールとは別のモジュールに置いて、
型の付いたパスだけを受け取るようにします。

```fsharp
module MyApp.Files

open System
open System.IO
open System.Threading.Tasks
open Singulink.IO

/// 親ディレクトリを作ってから、ファイルへ文字列を書き出す。
let writeText (path: IAbsoluteFilePath) (content: string) : Task<unit> =
    task {
        path.ParentDirectory.Create()
        do! File.WriteAllTextAsync(path.PathExport, content)
    }

/// 1つのディレクトリにある項目を、名前の順の一覧にする。
/// ファイルシステムが返す順は決まっていないので、処理の順序と出力が実行ごとに変わらないように並べる。
let sortedByName (paths: 'Path seq when 'Path :> IPath) : 'Path list =
    paths
    |> Seq.sortWith (fun x y -> String.CompareOrdinal(x.Name, y.Name))
    |> List.ofSeq
```

- 書き出す関数が親ディレクトリを作る所まで持ちます。
  書き出し先の親が無い場合の扱いを、呼び出し側ごとに書かずに済みます。
- 列挙には`GetChildFiles`と`GetChildDirectories`を使います。
  型の付いたパスが返るので、文字列へ戻して組み立て直しません。
  返る順は決まっていないので、名前の順に並べてから処理します。
- 削除では、消す対象を名前でも絞ります。
  型が保証するのはパスの形だけで、消してよい範囲は決まりません。
  書き出さなかったディレクトリを消して同期する処理なら、
  自分が書き出すものに付ける名前の接頭辞と、今回書き出した名前の集合で絞ります。

## テストでも型の付いたパスを使う

テストが文字列でパスを組み立てると、読み込みの規則を通っていないパスが本体へ渡ります。
一時ディレクトリの下のパスも、失敗の報告に添えるだけの実在しないパスも、
型の付いたパスとして作る入口をテストの側に用意します。
利用者が渡す`../x.md`のようなパスがカレントディレクトリを基準に解決されることは、
読み込みの境界のテストとして固定します。
実装は[test.md](./test.md)にあります。

## 型を付けても残ること

- ルートのディレクトリの`ParentDirectory`は`null`です。
  ディレクトリの親を辿る処理は、`Option.ofObj`で受けます。
- ライブラリを更新するときは、以下を確かめます。
  - プロジェクトの`TargetFramework`が、ライブラリの対応するフレームワークに入っていること。
  - 文字列へ戻した値の末尾の区切り文字に頼っている箇所が無いこと。
  - 読み込みの境界のテストが通ること。
