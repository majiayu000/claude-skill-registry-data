---
name: pure-core-io-shell
description: Keep F# transformations as functions from values to values and gather file, network, environment variable, and clock access into a thin shell that reads, transforms, and writes, with the transformation files compiled before the shell. Use when writing or reviewing F# code where a transformation takes a path or URL and reads it, embeds a script as a string, adds a path to an error message, reads an environment variable, or needs the network or a browser to test.
user-invocable: false
---

# 変換は値から値への関数にして入出力を殻へ集める

F#で何かを読んで変換して書き出す処理は、
変換を値を受けて値を返す関数にして、
ファイルの読み書きやネットワークや環境変数や時刻のような外の世界との接触を殻へ集めてください。
殻は読む、変換する、書くを繋ぐだけの薄い合成にします。

変換の正しさを、ファイルもネットワークも使わずに確かめられるようにするためです。
変換のテストは文字列や組み立てた値を直接渡すだけになり、速く決定的になります。

## 変換か殻かは入力と出力が値で閉じているかで決める

パスやURLを受け取って中身を読む関数は、変換ではなく殻です。
変換は読んだ中身を受け取る形にします。

```fsharp
/// 変換。1行に1つずつ名前を書いた中身を受け取って、空の行を除いて並べ替えた名前を返す。
let sortedNames (text: string) : string list =
    text.Split '\n'
    |> Array.map _.Trim()
    |> Array.filter (fun name -> name <> "")
    |> Array.sort
    |> List.ofArray

/// 殻。読んで、変換して、書く。
let writeSortedNames (input: IAbsoluteFilePath) (output: IAbsoluteFilePath) : Task<unit> =
    task {
        let! text = File.ReadAllTextAsync input.PathExport
        do! File.WriteAllLinesAsync(output.PathExport, sortedNames text)
    }
```

## コンパイルの順序を境界の検査に使う

F#のファイルは、fsprojの`Compile`で自分より前に並んだファイルしか参照できません。
変換のファイルを殻のファイルより前に置き、プログラムの入口を最後に置きます。
変換が入出力のモジュールを参照できなくなるので、並びそのものが境界の検査になります。
変換の側が入出力の型を必要としたら、境界の引き方が間違っている合図です。

## 失敗の出どころは殻が添える

変換は、読んだものがどのファイルやURLから来たのかを知りません。
変換は失敗の内訳だけを`Result`で返し、
パスやURLのような出どころは、それを知っている殻が添えます。

```fsharp
/// テンプレートのプレースホルダと差し込む値の食い違い。
type Mismatch =
    { Unresolved: string list
      Unused: string list }
```

変換の`render`は、差し込む値とテンプレートの文字列だけを受け取って、
`Result<string, Mismatch>`を返します。
テンプレートのパスは、殻の側の`renderOrFail`が添えます。

```fsharp
/// 食い違った時の、テンプレートのパスと内訳。
exception PlaceholderMismatch of path: IAbsoluteFilePath * mismatch: Mismatch

/// テンプレートへ値を差し込む。
/// どのファイルを直せばよいのかが分かるように、テンプレートのパスを添えて送出する。
let renderOrFail
    (path: IAbsoluteFilePath)
    (values: Map<string, string>)
    (template: string)
    : string =
    match render values template with
    | Ok rendered -> rendered
    | Error mismatch -> raise (PlaceholderMismatch(path, mismatch))
```

## 設定は入口の近くで1回だけ読む

環境変数や既定の値を読む場所は1つの関数だけにして、
読んだ結果を設定のレコードとして渡します。
やり直しの間隔のような待ち時間も、設定に含めます。

```fsharp
/// 取得と読み出しのしかた。
type Settings =
    {
        /// 一時的な失敗をやり直すまでの待ち時間。
        RetryDelays: TimeSpan list
        /// 取得した結果を置くディレクトリ。
        Cache: IAbsoluteDirectoryPath
    }

/// 既定の設定。環境変数を読むのはここだけにする。
let defaultSettings () : Settings =
    let cache =
        match Environment.GetEnvironmentVariable "MY_APP_CACHE" with
        | null -> DirectoryPath.GetTemp() + Paths.parseRelativeDirectory "my-app"
        | path -> Paths.resolveDirectory path

    { RetryDelays = [ TimeSpan.FromSeconds 1.0; TimeSpan.FromSeconds 2.0 ]
      Cache = cache }
```

殻のテストは、プロセスの全体の環境変数を書き換えずに、
一時ディレクトリと0の待ち時間を設定として渡せます。

## 取得した結果を置いて取得と変換を分ける

取得した結果を、構造化した中間のデータやスナップショットとして置きます。
後段の変換は置いたものだけを読み、取りに行くのは更新する時だけにします。

変換は取得なしで何度でも回せるようになります。
変換を直している間に取得元の内容が変わっても、生成物の差分に混ざらないので、
差分が変換の違いなのか内容の違いなのかを見分けられます。

## 文字列として埋め込んだコードは型のある実装へ移す

ブラウザへ渡すJavaScriptやシェルのスクリプトを文字列として埋め込むと、
その変換はF#の型検査とテストの外へ出て、確かめるたびにブラウザやシェルの起動が要ります。
F#の実装へ移してください。

描画にJavaScriptの実行が要るサイトを取得する場合のように、やむを得ず残すときは、
取得の層として差し替えられるように隔離します。
後から移すときは、移す前後で生成物が一致することのように、等しさを確かめる方法を添えます。

## 分け方の程度

値として閉じていることと、入力を書き換えないことは別です。
渡されたDOMのような可変の構造をその場で書き換える変換は、
外の世界への効果が無くても、入力を消費します。
書き換える場合は、入力が消費されることと、
読む前に1回だけ掛けるというような順序の約束を、ドキュメントコメントに書きます。

分ける単位はモジュールに限りません。
変換と殻が同じモジュールにあっても、関数として分かれていれば足ります。

外部のサービスとの同期のように、入出力が主体で境界をきれいに引けない処理は、
無理に層を分けません。
設定を渡せるようにして、モックのサーバと一時ディレクトリで検査します。
