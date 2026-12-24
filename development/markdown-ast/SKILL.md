---
name: markdown-ast
description: Read Markdown structure in F# from the Markdig syntax tree with one shared pipeline that enables the extensions the documents use, instead of interpreting links, headings, or code blocks with string operations, regular expressions, or hand-written parsers. Use when writing or reviewing F# code that extracts, checks, or rewrites links, headings, code blocks, or other Markdown syntax.
user-invocable: false
---

# Markdownの構造はMarkdigの木から読む

F#でMarkdownの文書からリンクや見出しやコードブロックを拾ったり、
書き換えたりするときは、
文字列の操作や正規表現や自前のパーサで文法を解釈せずに、
[Markdig](https://github.com/xoofx/markdig)で構文木へ読んで、ノードの型で拾ってください。

Markdownの文法は、短い自前の解釈では読み切れません。
`[表示名](参照先)`の形を探すだけの処理でも、以下のような所で間違えます。

- コードスパンやコードブロックの中に書かれたリンクの記法を、リンクとして拾う。
- 表示名や参照先に括弧があると、参照先を途中で切る。
- `[表示名](参照先 "題")`の題まで参照先に含める。
- `[表示名][ラベル]`のように、参照先を別の行で定義するリンクを拾えない。

見出しも同じです。
行頭の`#`を数える処理は、コードブロックの中の`#`で始まる行を見出しとして拾い、
下線で書く見出しを拾えません。
Markdigは[CommonMark](https://commonmark.org/)の仕様に沿って読むので、これらを読み違えません。

Markdigがまだ依存関係に無いことは、自前で解釈する理由にしません。
fsprojの`PackageReference`に追加してください。

## 読む設定は1箇所に置く

`MarkdownPipeline`は1つのモジュールに1つだけ作って、文書を読む全ての箇所から同じ設定を使います。
箇所ごとに作ると有効にした拡張がずれて、同じ文書を箇所ごとに違う文法で読むことになります。

```fsharp
open Markdig
open Markdig.Syntax
open Markdig.Syntax.Inlines

/// 文書を読む設定。
/// 文書が脚注を使うので、脚注の拡張を入れる。
/// 元の文字列の範囲を使うので、インラインの位置も記録させる。
let private pipeline: MarkdownPipeline =
    MarkdownPipelineBuilder().UseFootnotes().UsePreciseSourceLocation().Build()

/// 文書の中のリンクと画像の参照先を、リンクや画像の始まる位置の順に並べる。
let linkUrls (markdown: string) : string list =
    Markdown.Parse(markdown, pipeline).Descendants<LinkInline>()
    // 脚注の本文は木の末尾へ移されるので、辿った順ではなく元の文字列の位置で並べる。
    |> Seq.sortBy _.Span.Start
    |> Seq.map _.Url
    |> List.ofSeq
```

拡張は、読む文書が実際に使う記法に合わせて選び、入れた理由をコメントに書きます。
拡張が足りないと、失敗せずに別の意味として読まれます。
例えば脚注の拡張を入れずに脚注のある文書を読むと、
本文に空白の無い脚注では、`[^1]: 本文`がリンクの参照先の定義として読まれて、
本文中の`[^1]`が脚注の本文を参照先に持つリンクになります。
本文に空白のある脚注は参照先の定義の形にならないので、リンクにはなりません。

## ノードの型で拾う

拾いたいものに当たるノードの型を、`Descendants`で列挙します。

- `LinkInline`はリンクと画像です。
  画像は`IsImage`が`true`になります。
  参照先を別の行で定義するリンクも、定義を引いた後の参照先を`Url`に持ちます。
- `AutolinkInline`は`<https://example.com>`の形のリンクです。
  `LinkInline`とは別の型なので、参照先を全て拾うなら両方を列挙します。
- `HeadingBlock`は見出しです。
  深さを`Level`に持ち、下線で書いた見出しも同じ型になります。
- `FencedCodeBlock`はフェンスで囲んだコードブロックで、言語の指定を`Info`に持ちます。
  字下げで書いたコードブロックも含めて拾うなら、親の型の`CodeBlock`を列挙します。

`Descendants`が返す順は木を辿った順で、文書に書かれた順とは限りません。
脚注の拡張は脚注の本文を木の末尾へ移すので、
脚注の中のリンクは、文書の途中に書かれていても最後に返ります。
始まる位置の順が要るなら、`Span`の`Start`で並べ替えます。

拾った文字列の形の判定は、Markdigの仕事ではありません。
参照先がURLのスキームで始まるかどうかのような判定は、
[fsharp-tasuke:parser-combinator](../parser-combinator/SKILL.md)に従ってパーサで書きます。

## Markdigが保証しないことは拾った結果で確かめる

Markdigは文法の誤りでは失敗しません。
閉じていないリンクは本文の文字として残り、定義の無いラベルを指す参照はリンクになりません。
文法の誤りを例外として受け取ることはできないので、
拾えるはずのものが拾えなかったことを誤りにしたいなら、拾った結果の側で確かめます。
ただし、引用やリストの入れ子が深すぎる文書では`ArgumentException`になります。
外から受け取った文書を読むなら、この例外をその文書の失敗として扱います。
必須の見出しがあることや、拾ったリンクが空でないことを検査して、
満たさなければその場で失敗させます。

以下も拾った結果の側で扱います。

- `[表示名]()`のような参照先が空のリンクは、`Url`が空の文字列のリンクとして拾われます。
  何も指さないリンクを誤りにするのか読み飛ばすのかを、使う所で決めます。
- `UsePreciseSourceLocation`を入れないと、インラインのノードの`Span`は正しい位置を持ちません。
  位置を使う処理は、位置を記録する設定で読んだ木だけに書きます。
- 脚注の拡張を入れると、本文から参照されていない脚注は木に残りません。
  その中のリンクは拾われず、書き換えの対象にもなりません。

自前の解釈をMarkdigへ置き換えるときは、拾う集合が変わります。
コードの中の記法は拾われなくなり、参照先を別の行で定義するリンクは拾われるようになります。
変わるのが直したかった誤りなのか、後続の処理が頼っていた挙動なのかを確かめて、
置き換える前の関数のコメントやテストが古い挙動を説明したまま残らないようにします。

## 書き換えは元の文字列の範囲を差し替える

文書の一部を書き換えるときは、木を書き出し直さずに、
ノードが持つ元の文字列の範囲だけを差し替えます。

`Markdown.Normalize`のように木からMarkdownを書き出し直すと、
下線で書いた見出しが`#`の見出しになり、リストの字下げが変わるなど、記法が揃え直されます。
書き換えたい所の他にも差分が出て、人が書いた文書の書き方を壊します。

```fsharp
/// 参照先をMarkdownの表記にする。
/// そのまま書いて同じ参照先として読み直せるならそのまま書き、
/// 空の参照先や、空白や括弧を含む参照先のように読み直せなければ、山括弧で囲んでエスケープする。
/// 改行を含む参照先のように、どちらの表記でも書けなければArgumentExceptionを送出する。
let private formatUrl (url: string) : string =
    // 表記は参照先を別の行で定義する側にも書き込むので、定義の形でも確かめる。
    let readsBack (notation: string) : bool =
        [ $"[x](%s{notation})"; $"[x]\n\n[x]: %s{notation}" ]
        |> List.forall (fun document ->
            Markdown.Parse(document, pipeline).Descendants<LinkInline>()
            |> Seq.tryExactlyOne
            |> Option.exists (fun link -> link.Url = url))

    let escaped =
        url.Replace("&", "&amp;").Replace("\\", "\\\\").Replace("<", "\\<").Replace(">", "\\>")

    [ url; $"<%s{escaped}>" ]
    |> List.tryFind readsBack
    |> Option.defaultWith (fun () -> invalidArg (nameof url) $"参照先として書けません: %s{url}")

/// リンクと画像の参照先を書き換える。元の文字列のうち、書き換わる参照先の範囲だけを差し替える。
/// rewriteには、エスケープや山括弧を解いた後の参照先を渡す。
/// 対象はLinkInlineだけで、`<https://example.com>`の形のリンクは書き換えない。
let rewriteUrls (rewrite: string -> string) (markdown: string) : string =
    let replacements =
        Markdown.Parse(markdown, pipeline).Descendants<LinkInline>()
        // 参照先が空のリンクは、差し替える範囲を持たない。
        |> Seq.filter (fun link -> not link.UrlSpan.IsEmpty)
        // 参照先を別の行で定義するリンクは定義の側の範囲を持つので、
        // 同じ定義を指すリンクの数だけ同じ範囲が現れる。
        |> Seq.distinctBy _.UrlSpan
        |> Seq.choose (fun link ->
            let rewritten = rewrite link.Url
            // 変わらない参照先は、元の表記のまま残す。
            if rewritten = link.Url then
                None
            else
                Some(link.UrlSpan, formatUrl rewritten))
        |> Seq.sortBy (fun (span, _) -> span.Start)
        |> List.ofSeq

    let folder (pieces: string list, position: int) (span: SourceSpan, notation: string) =
        let before = markdown.Substring(position, span.Start - position)
        notation :: before :: pieces, span.End + 1

    let pieces, position = List.fold folder ([], 0) replacements
    markdown.Substring position :: pieces |> List.rev |> String.concat ""
```

`Span`の`End`は範囲の最後の文字の位置で、範囲の次の位置ではありません。

`UrlSpan`の範囲にあるのは、書かれたままの表記です。
`[表示名](<a b.md>)`の山括弧も、バックスラッシュのエスケープも、`&amp;`のような文字参照も含みます。
`Url`はそれらを解いた後の値なので、判定や組み立てには`Url`を使い、
書き戻す時に表記へ直します。
範囲の文字列をそのまま加工して書き戻すと、
山括弧の外へ文字を足してリンクでなくしたり、エスケープの途中を書き換えたりします。

書き戻す表記は、その表記だけを書いた小さな文書を読み直して、同じ参照先になることで確かめます。
空白を含む参照先や、括弧の対応が取れていない参照先は、そのまま書くとリンクとして読まれません。
インラインの形と、参照先を別の行で定義する形の、両方で確かめます。
空の参照先は`[表示名]()`とは書けても、定義の側には`<>`としか書けないためです。

この確かめ方は、書き戻す先の周りの文を見ません。
閉じていないバッククォートの後ろにあるリンクへ、バッククォートを含む参照先を書き戻すと、
前のバッククォートと組になってコードとして読まれ、リンクでなくなります。
書き換えでリンクが減っては困るなら、書き換えた後の文書を`linkUrls`で読み直して確かめます。

## テスト

自前の解釈が間違える入力を、テストに固定します。
設定から拡張を外したり、後から文字列の操作へ戻したりした時に気付けるようにするためです。

- コードスパンとコードブロックの中に書いた記法を拾わないこと。
- 表示名や参照先に括弧があるリンクと、題の付いたリンクの参照先を正しく拾うこと。
- 参照先を別の行で定義するリンクを拾うこと。
- 有効にした拡張の記法を、拡張の記法として読むこと。
  脚注の拡張なら、脚注がリンクとして拾われないことを確かめます。
  確かめる脚注は、本文に空白の無いものにします。
  本文に空白があると、拡張を外してもリンクとして拾われないので、テストが成功したままになります。

## 対象外

- 文書からフロントマターを切り出す処理のように、行を単位にして文書を分ける処理。
  [fsharp-tasuke:parser-combinator](../parser-combinator/SKILL.md)に従います。
- Markdownの文書を新しく組み立てて書き出す処理。
  このスキルが扱うのは、既にある文書を読む側と、その一部を書き換える側です。
