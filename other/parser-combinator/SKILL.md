---
name: parser-combinator
description: Check, extract, and rewrite the shape of strings in F# with XParsec parser combinators instead of regular expressions. Use when writing or reviewing F# code that matches, extracts, or replaces patterns in text.
user-invocable: false
---

# 文字列の形の判定と書き換えはパーサコンビネータで書く

F#で文字列の形を判定したり、
文字列から値を取り出したり書き換えたりするときは、
正規表現(`System.Text.RegularExpressions.Regex`)ではなく、
パーサコンビネータの[XParsec](https://roboz0r.github.io/XParsec/)で書いてください。

正規表現は量指定子と先読みと行頭行末の指定が1行に詰まって読みにくく、
部品に名前を付けて使い回すこともできません。
パーサコンビネータなら、
「改行を跨がない空白」や「行の残り」のような部品をF#の値として名前を付けて定義し、
それらを組み合わせて大きなパーサを作れます。
取り出した値もパーサの結果として型の付いたまま受け取れます。

XParsecがまだ依存関係に無いことは、正規表現で済ませる理由にしません。
fsprojの`PackageReference`に追加してください。
プロジェクトが既に[FParsec](https://www.quanttec.com/fparsec/)を使っている場合は、
そちらに合わせて構いません。

## 対象

以下のような処理はパーサで書きます。

- 外部のコマンドの出力や文書の行のように、決まった形を持つテキストの判定や切り出し。
- 文書の中から決まった形の箇所を探して、置き換えたり取り除いたりする処理。

以下は対象外です。

- 固定の文字列の検索や比較のように、
  `String.StartsWith`や`String.Contains`などの既存のメソッドだけで済む処理。
- JSONやHTMLやMarkdownやYAMLのように、専用のライブラリがある形式の文法の解釈。
  JSONは[fsharp-tasuke:json-record](../json-record/SKILL.md)に、
  Markdownは[fsharp-tasuke:markdown-ast](../markdown-ast/SKILL.md)に、
  YAMLは[fsharp-tasuke:yaml-record](../yaml-record/SKILL.md)に従います。

専用のライブラリへ任せるのは、その形式の文法の解釈です。
文書からその形式の部分を切り出す処理や、ライブラリが返した文字列の形の判定は、パーサで書きます。
例えばMarkdownの中のリンクはMarkdownのライブラリで拾い、
拾った参照先がURLのスキームで始まるかどうかはパーサで判定します。
YAMLのフロントマターは、区切りの行で文書から切り出す所をパーサで書き、
切り出した中身をYAMLのライブラリで読みます。

## 書き方

以下のようにopenして、文字列を読むパーサの型の別名を定義します。

```fsharp
open System
open XParsec
open XParsec.Parsers
open XParsec.CharParsers

/// 状態を持たない、文字列を読むパーサ。
type TextParser<'a> = Parser<'a, char, unit, ReadableString>
```

部品には名前とドキュメントコメントを付けて、
文字列の処理を共通に担うモジュールへ置きます。

```fsharp
/// 改行を跨がない空白1文字。
/// 行の中の空白を読み飛ばす時に、後続の行まで巻き込まないようにする。
let private isInlineSpace (c: char) : bool =
    Char.IsWhiteSpace c && c <> '\r' && c <> '\n'

/// 行内の空白を0個以上読み飛ばす。
let inlineSpaces: TextParser<unit> = skipManySatisfies isInlineSpace

/// 行の残りを改行の手前まで読む。空でもよい。
let restOfLine: TextParser<string> = manyChars (satisfy (fun c -> c <> '\r' && c <> '\n'))
```

空白の連なりを1つへ潰す部品のように、対象にする文字の集合が用途で変わる部品は、
対象の文字の集合とその理由をドキュメントコメントに書きます。
HTMLの表示に合わせて潰すなら、対象はASCIIの空白で、全角空白は本文の文字として残します。

入力の全体を読むパーサは、最後に`eof`を置きます。
読み残しを黙って捨てずに、想定外の入力として失敗させるためです。

失敗は握り潰さずに呼び出し側へ伝えます。
人に見せるときは、
`ErrorFormatting.formatStringError`で失敗した位置と期待したものを含む説明に整形できます。

```fsharp
/// 入力の全体をパーサで読む。
let parseAll (p: TextParser<'a>) (text: string) : Result<'a, string> =
    match (p .>> eof) (Reader.ofString text ()) with
    | Ok value -> Ok value
    | Error error -> Error(ErrorFormatting.formatStringError text error)
```

## 繰り返しは読んだ分を後続へ返さない

XParsecの`<|>`と`choice`は、
選択肢が途中まで読んでから失敗しても、
読み始めの位置へ戻って次の選択肢を試します。

一方で`many`や`manyChars`のような繰り返しは、
取れるだけ取ってから先へ進み、
読んだ分を後続のパーサへ返しません。
正規表現の`(.*),`では`.*`が読み過ぎた分を後戻りして`,`へ譲りますが、
`manyChars anyChar .>> pchar ','`は`,`も含めて入力の最後まで読んでしまい、
後続の`pchar ','`が失敗します。

繰り返す文字の集合と直後の区切りが重ならないように組み立ててください。
上の例なら、区切りの文字を繰り返しの集合から外して、
`manyChars (satisfy (fun c -> c <> ','))`と書きます。

## 文書の中を探して置き換える

正規表現の`Regex.Matches`や`Regex.Replace`に当たる処理は、
文字列を先頭から走査して、パーサが読めた箇所を列挙する部品の上に書きます。
読めなかった位置は1文字進めて、読み直します。
`findAll`、`tryFind`、`replace`、`remove`として共通のモジュールへ置きます。
実装は[parts.md](./parts.md)にあります。

```fsharp
/// 角括弧で囲んだ数字の注釈。
let private annotation: TextParser<string> =
    pchar '[' >>. many1Chars (satisfy Char.IsDigit) .>> pchar ']'

/// 文書の中の注釈の番号を、現れた順に並べる。
let annotationNumbers (text: string) : string list =
    findAll annotation text |> List.map _.Value

/// 文書から注釈を取り除く。
let removeAnnotations (text: string) : string = remove annotation text
```

走査の部品は、以下を守って実装します。

- 何も読み進めない成功は、一致として扱いません。
  `skipManySatisfies`のように0文字でも成功するパーサを渡された時に、
  同じ位置で止まり続けて終わらなくなります。
- 置き換えた後の文字列を読み直しません。
  走査するのは元の文字列だけにします。
  読み直すと、`a`を`aa`へ置き換えるような処理が終わらなくなり、
  差し込んだ値の中にある同じ形まで置き換えられます。
- 列挙は`seq`で遅延させます。
  最初の一致だけが要る時に、文書の残りを走査しないようにします。

## 行を単位に読む

正規表現の`^`と`$`に当たる行頭と行末の判定は、
入力を読み進めないパーサの`lineStart`と`lineEnd`として共通のモジュールへ置きます。
走査と組み合わせると、行の全体が決まった形になっている箇所だけを拾えます。

```fsharp
/// 「出典: 」で始まる行。行の途中にある「出典: 」は拾わない。
let sourceLine (text: string) : string option =
    tryFind (lineStart >>. pstring "出典: " >>. restOfLine .>> lineEnd) text
    |> Option.map _.Value
```

フロントマターの区切りの行のように、行の形ではなく行の中身で選ぶときは、
次の1行を関数が受け付けた時だけ読み進める`lineChoose`を使います。
受け付けなかった行は読み進めずに失敗するので、後続のパーサがその行を読めます。
これらの実装も[parts.md](./parts.md)にあります。

行を単位にする部品は、`\n`を改行として見ます。
入口で`\r\n`を`\n`へ揃えてから渡すか、部品の側で`\r\n`も改行として扱うかを決めて、
共通のモジュールのコメントに書きます。
揃えていない入力を`\n`だけを見る部品へ渡すと、
行の末尾に`\r`が残り、行末の判定も合わなくなります。
