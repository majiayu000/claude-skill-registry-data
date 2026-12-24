---
name: cli-argument
description: Declare F# command-line arguments as Argu discriminated unions with named options and the ExactlyOnce, Mandatory, and Unique attributes, instead of matching on argv by hand. Use when writing or reviewing F# code that defines CLI arguments or subcommands, parses argv, prints usage, or decides exit codes.
user-invocable: false
---

# コマンドライン引数はArguの判別共用体で宣言する

F#でコマンドライン引数を受け取るときは、
`argv`を手でパターンマッチせずに、
[Argu](https://fsprojects.github.io/Argu/)の判別共用体として宣言してください。

手で解析すると、使い方の文字列と`match`の並びと文書を別々に保つことになり、
足したり並べ替えたりするうちに食い違います。
Arguでは判別共用体のケースの並びが、受け付ける引数とヘルプの両方を決めます。
必須かどうかと繰り返せるかどうかも属性として型に書けるので、
個数の検査を手で書く必要がありません。

Arguがまだ依存関係に無いことは、手で解析する理由にしません。
fsprojの`PackageReference`に追加してください。

## 引数は名前付きのオプションにする

引数は原則として位置引数にせず、`--input <path>`のような名前付きのオプションにします。
位置引数は順序を覚えていないと書けず、
引数を足したり並べ替えたりすると、呼び出す側が黙って壊れます。

```fsharp
module Convert =
    [<Struct>]
    type Args =
        | [<ExactlyOnce>] Input of path: string
        | [<Mandatory>] Tag of name: string
        | [<Unique>] Title of text: string
        | Exclude of pattern: string

        interface IArgParserTemplate with
            member this.Usage =
                match this with
                | Input _ -> "読むファイルのパス。"
                | Tag _ -> "付けるタグ。1つ以上を渡す。"
                | Title _ -> "題名。省略すると入力から決める。"
                | Exclude _ -> "除く行の形。繰り返せる。"
```

ケースの名前がオプションの名前になり、`Markdown_Output`は`--markdown-output`になります。
フィールドの名前は`--input <path>`の`<path>`のように、ヘルプの値の名前になります。
ケースの並びがそのままヘルプの並びになるので、見せたい順に宣言します。

何回渡せるかは属性で宣言します。

|      | 1回だけ       | 繰り返せる  |
| ---- | ------------- | ----------- |
| 必須 | `ExactlyOnce` | `Mandatory` |
| 任意 | `Unique`      | 属性なし    |

違反した引数も未知のオプションも、`ArguParseException`になります。
繰り返したオプションは、`GetResults`で渡した順に取り出せます。

複数のコマンドが同じ名前のケースを持つので、
引数の判別共用体は1つずつモジュールへ入れます。
理由は[fsharp-tasuke:discriminated-union](../discriminated-union/SKILL.md)にあります。

Ionide.Analyzersは、
プリミティブなフィールドだけを持つ判別共用体を構造体にするように提案します(IONIDE-012)。
引数の判別共用体はこれに当たるので、`[<Struct>]`を付けます。
構造体の判別共用体でも、
`Input of path: string`と`Output of path: string`のように、
型が同じフィールドはケースの間で同じ名前を持てます。
構造体にするために、ヘルプに出るフィールドの名前を変える必要はありません。

## サブコマンド

サブコマンドは、`ParseResults`をフィールドに持つケースとして宣言します。

```fsharp
module RootCommand =
    [<CliPrefix(CliPrefix.None); HelpFlags("--help", "-h", "help")>]
    type Args =
        | Convert of ParseResults<Convert.Args>
        | Preview of ParseResults<Convert.Args>
        | [<SubCommand>] Check

        interface IArgParserTemplate with
            member this.Usage =
                match this with
                | Convert _ -> "ファイルを変換して書き出す。"
                | Preview _ -> "変換した結果を書き出さずに表示する。"
                | Check -> "設定を検査する。"
```

- サブコマンドを並べる型には`CliPrefix(CliPrefix.None)`を付けて、
  `convert`のように接頭辞の無い名前で呼べるようにします。
- `CliPrefix`を型へ付けると、Arguが用意するヘルプのフラグからも接頭辞が落ちて、
  `help`だけになります。
  `--help`が通るように、`HelpFlags`を組にして明示します。
- 引数を取らないサブコマンドには`[<SubCommand>]`を付けます。
  付けないとスイッチとして扱われて、`GetSubCommand`で取り出せません。
- 同じ形の引数を取るコマンドは、上の`Convert.Args`のように引数の型を使い回します。

## Arguが保証しないことは取り出す所で確かめる

パスは`string`で受けて、取り出す所で`PostProcessResult`を通して型の付いたパスへ解決します。
`PostProcessResult`へ渡した関数が送出した例外は、
どの引数の誤りなのかを添えた`ArguParseException`になるので、
読めないパスも使い方の誤りとして報告できます。
パスの型は[fsharp-tasuke:typed-path](../typed-path/SKILL.md)にあります。

```fsharp
let input = args.PostProcessResult(Convert.Input, Paths.resolveFile)
```

`--source`と`--output`を渡した順に対応させるような、
組になる繰り返しのオプションの個数は、Arguが保証しません。
両方に`Mandatory`を付けても、個数が揃うとは限りません。
取り出す所で個数を比べて、揃っていなければ`Raise`で使い方の誤りとして止めます。
`List.zip`へそのまま渡すと例外になり、
短い方に合わせる関数を使うと余った分が黙って捨てられます。

```fsharp
let pairs (args: ParseResults<Pair.Args>) : (string * string) list =
    let sources = args.GetResults Pair.Source
    let outputs = args.GetResults Pair.Output

    if List.length sources = List.length outputs then
        List.zip sources outputs
    else
        args.Raise
            $"--sourceが%d{List.length sources}個で--outputが%d{List.length outputs}個なので、組になっていません。"
```

この検査は、書き出しのような副作用を始める前に済ませます。
途中まで書き出してから止まると、半端な結果が残ります。

URLの末尾の`/`の正規化のように、値の型が持つべき不変条件は、
コマンドライン引数の入口ではなく、その型を持つモジュールの入口に置きます。
コマンドライン引数の側で正規化すると、
テストや他の入口がレコードを直接組み立てる経路が、不変条件を素通りします。

## 終了コードは自分で決める

```fsharp
[<EntryPoint>]
let main argv =
    let parser = ArgumentParser.Create<RootCommand.Args>(programName = "my-app")

    try
        match (parser.ParseCommandLine argv).GetSubCommand() with
        | RootCommand.Convert sub -> runConvert sub
        | RootCommand.Preview sub -> runPreview sub
        | RootCommand.Check -> runCheck ()
    with :? ArguParseException as e ->
        // ヘルプの要求は求めた通りの結果なので、標準出力へ出して正常終了にする。
        if e.ErrorCode = ErrorCode.HelpText then
            printfn $"%s{e.Message}"
            0
        else
            eprintfn $"%s{e.Message}"
            1
```

- Arguは既定で、使い方の誤りもヘルプの要求も`ArguParseException`として送出します。
  これを受けて、ヘルプの要求は標準出力へ出して0を、
  それ以外は理由を標準エラー出力へ出して1を返します。
- `errorHandler`へ`ProcessExiter`を渡すことはしません。
  その場でプロセスが終わるので、テストから`main`を呼べなくなります。
- 引数が1つも無いと、`GetSubCommand`がサブコマンドの指定が無いという誤りにします。
  引数が無いときに使い方を表示するかどうかと、
  全てのサブコマンドの使い方を展開して見せるかどうかは、コマンドの規模で決めます。

## テスト

同じ型の引数を取るケースが並ぶと、取り違えても型では気付けません。
以下をテストで固定します。

- コマンドの名前とそこへ辿り着く引数の表を、判別共用体で宣言した順に持ちます。
  パースした結果を名前へ落として、表の名前と一致することを確かめます。
- ヘルプに全ての末端のサブコマンドが宣言した順で並ぶことを確かめます。
  引数を取らないサブコマンドは自分の使い方の見出しを持たず、
  親の一覧の1行にしかならないので、見出しで探す検査からは外します。
- コマンドライン引数と終了コードの表を持って、`main`を呼んで確かめます。
  ヘルプの要求が0になることと、
  未知のサブコマンドや足りない引数や未知のオプションが1になることを含めます。
