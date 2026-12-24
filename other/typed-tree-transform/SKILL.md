---
name: typed-tree-transform
description: Read documents and structured data into a typed tree, transform the tree, and render it once at the end, instead of rewriting strings, DOM nodes, or rendered output in stages. Use when writing a program that converts or generates HTML, Markdown, XML, configuration, or code, when concatenating rendered fragments, or when rewriting text with regular expressions or line-by-line state machines. Reading or transforming JSON, YAML, XML, TOML, or CSV that can be done entirely on the command line belongs to `prefer-jq` and `prefer-yq` instead.
user-invocable: false
---

# 文字列やDOMのまま加工せず、型のある木へ読んで書き換える

文書や構造化データを変換する時は、
文字列やDOMを段階的に書き換えたり、
書き出した文字列を読み直して加工したりせず、
型のある木へ読んでから書き換え、
最後に1回だけ書き出してください。

文字列のまま加工すると、
節の切れ目や脚注のラベルのように構造として分かっていたものを、
表記から推し量り直すことになります。
断片を文字列で連結すると、
ラベルやidの重なりのような全体でしか決まらない不変条件が、
連結の中に隠れて壊れます。
型のある木の上の変換なら、正しさを型とテストで守れます。

## 形

- 入力は、既存のパーサやASTライブラリで読める形式ならそれを使います。
  自前のパーサは、形式の境界条件で間違えやすいためです。
- 木の型も、既存のライブラリの木で足りるならそれを使います。
  自前で木を定義するのは、変換に要る形が既存の木と合わない時だけにします。
- HTMLのパーサが返すDOMは、入力を読む段にだけ使い、変換の対象にする木には数えません。
  どのノードも同じ型の要素で、節や表のような構造を要素名や属性の文字列から調べ直すことになるためです。
- 変換は木の上の純粋な関数として書き、書き出しは最後の1回だけにします。
- 断片を合成する時は、文字列ではなく木を繋ぎます。
- 境界を越えて値を渡す必要がある時は、書き出した文字列ではなく、型の値をシリアライズして渡します。
  受け取った側が、表記から構造を推し量り直さずに済むためです。

## 型は段階的に付ける

最初から全体を専用の型へ読もうとしないでください。
まず汎用の木へ読み、形が安定していて変換が要る部分だけを専用の型へ読みます。
全体を専用の型にすると、入力の形が少し揺れただけで全体が読めなくなるためです。

書き戻すだけの値は、数値や日付へ無理に解釈しません。
解釈しても書き戻すだけなら、表記の揺れを相手にする負担だけが増えます。

リンクや画像のURLは例外で、書き戻すだけでも文字列のまま持たず、読む時にURLの型へ解釈します。
外部から来たURLは、書き出しで記号をエスケープしても`javascript:`のようなスキームが残り、
HTMLとして表示される生成物では、リンクを押した人のブラウザでスクリプトが動くためです。
木に入れるのは、URLとして解釈できて、許可したスキームのものだけにします。
通せなかったURLはリンクにせず、読み切れなかった部分と同じように報告してください。

未知の項目を保つ必要がある形式では、
専用の型へ読む時に未知の項目を落とさないようにします。
専用の型に汎用の木のままの残りを持たせるなどして、書き出す時に戻せる形にしてください。

## 読み切れなかった部分

専用の型で読み切れなかった部分は、
中身を黙って落とさず、理由を添えて汎用の木のまま残し、報告してください。
全体を失敗させることもしません。
黙って落とすと生成物から内容が消えたことに気付けず、
全体を失敗させると読めた部分まで使えなくなるためです。

汎用のまま残すのが正常な場合と、
専用の型で読もうとして失敗した場合は区別し、
後者だけを報告します。
型を緩めるか、汎用のままにするかを決める材料になります。

木で表せない書き方が要る場合は、
文字列のまま持つケースを型の上に明示的に置きます。
そこだけ検証が効かなくなるので、
置き場所を見えるように限定してください。
このケースの中身は、書き出しでエスケープされずにそのまま出力されます。
外部から来た値を入れると、HTMLとして表示される生成物ではスクリプトの埋め込みになるので、
入れるのは自分で書いた決まった断片だけにします。
外部から来た値は、エスケープされるテキストのケースへ入れてください。
入力に現れる構造を木のケースで表せない時も、このケースへは入れず、木にケースを足します。

## 全体でしか決まらない不変条件

脚注のラベル、見出しの深さ、idの重なりのように全体でしか決まらないものは、
断片ごとに決めず、木を繋ぐ段で決めます。
断片ごとに文字列で作ると衝突しますが、
木の上で全体を見て1回で振り直せば衝突しません。
ラベルで参照と定義を結び付けている場合は、断片ごとに一意な値へ付け替えてから繋ぎます。
同じラベルのまま繋ぐと、どの参照がどの定義のものか分からなくなるためです。
どこからも参照されなくなった定義を取り除くような後始末も、同じ段にまとめます。

## 例

TypeScriptで書いた、HTMLの記事を読んでMarkdownへ書き出す変換の、間に置く木の型の例です。
型の置き方を示すための例なので、木のケースは省いています。
他の言語や形式でも同じ形になります。

入力のDOMは変換の対象にしません。
MarkdownのライブラリのASTは、標準のノードに専用の型で読んだ節を置く場所がありません。
ノードを拡張できるライブラリもありますが、
変換を書き出しのライブラリに依存させないために、間に置く木を自前で定義しています。

```typescript
type Inline =
  | { kind: "text"; value: string }
  // URLは文字列のまま持たず、`readUrl`を通ったものだけを持ちます。
  | { kind: "link"; url: URL; children: Inline[] }
  | { kind: "footnoteReference"; label: string };

// 汎用の木です。どの節もまずこの形へ読みます。
// 例なのでケースを省いています。
// 実際には、リストや表やコードブロックのように、入力に現れる構造を全て表せるだけのケースを持たせます。
type Block =
  | { kind: "heading"; depth: number; children: Inline[] }
  | { kind: "paragraph"; children: Inline[] }
  // 木で表せない書き方を、書き出す文字列のまま持つ逃げ道です。
  // 自分で書いた決まった断片だけを入れます。ケースが足りなくて表せない入力の構造は入れません。
  | { kind: "raw"; markdown: string };

// 同じ名前の項目が並んでも落とさないように、項目は配列で持ちます。
// 値は書き戻すだけなので解釈しません。
type Field = { name: string; value: Inline[] };

// 項目の間の段落のように、項目ではないのが正常な残りは、汎用の木のまま元の並び順の位置に持ちます。
// 項目を読もうとして失敗した時は、`other`へ入れずに節ごと`unreadable`にします。
type ProfileItem = { kind: "field"; field: Field } | { kind: "other"; block: Block };

type Section =
  // 専用の型で読めた節です。
  | { kind: "profile"; name: string; items: ProfileItem[] }
  // 汎用のまま残すのが正常な節です。
  | { kind: "generic"; blocks: Block[] }
  // 専用の型で読もうとして失敗した節です。理由を添えて汎用のまま残します。
  | { kind: "unreadable"; reason: string; blocks: Block[] };

// 脚注の定義です。同じラベルの`footnoteReference`と対になります。
type Footnote = { label: string; children: Block[] };

type Article = { title: string; sections: Section[]; footnotes: Footnote[] };

const allowedProtocols: ReadonlySet<string> = new Set(["http:", "https:", "mailto:"]);

// 外部から来たURLは、URLとして解釈できて、許可したスキームのものだけを通します。
// 相対URLは、記事の場所を基準にして解決します。
// 例なので、`#section`のような文書の中へのリンクを別のケースに分けることは省いています。
function readUrl(href: string, base: URL): URL | undefined {
  const url = URL.parse(href, base);
  return url != null && allowedProtocols.has(url.protocol) ? url : undefined;
}

// 節の選別は木の書き換えです。文字列には触れません。
// 落とした節からしか参照されていなかった脚注の定義は、書き出す前に脚注を整える段で取り除きます。
function dropSections(article: Article, drop: (section: Section) => boolean): Article {
  return { ...article, sections: article.sections.filter((section) => !drop(section)) };
}

// 汎用のまま残すのが正常な節は報告せず、読もうとして失敗した節だけを報告します。
// 例なので、`readUrl`が通さなかったURLの報告は省いています。
function unreadableReasons(article: Article): string[] {
  return article.sections.flatMap((section) =>
    section.kind === "unreadable" ? [section.reason] : [],
  );
}
```

Markdownへの書き出しは、`Article`を受け取る関数を1つだけ用意して、最後に呼びます。
この関数は`Article`をMarkdownのライブラリのASTへ写すだけにして、文字列にするのはライブラリに任せます。
記法のエスケープを自前で書くと、形式の境界条件で間違えやすいためです。
複数の記事を1つにまとめる時は、書き出した文字列ではなく`Article`を繋ぎます。
脚注のラベルは、繋ぐ前に記事ごとに一意な値へ付け替えておきます。

脚注は、書き出す前に1回だけ整えます。
節や他の脚注から辿れなくなった定義を取り除いてから、ラベルを通し番号へ振り直します。
節を落とすたびに定義を取り除こうとすると、落とす処理ごとに同じ後始末が要り、
1つでも忘れると落とした節の脚注の本文が生成物に残るためです。
参照と定義の両方が木の上にあるので、節を落とした後でも記事を繋いだ後でも、対応を保ったまま整えられます。

## 対象外

- コメントや整形を保つことが要件の、人間が編集するファイル。
  書き出しで整形が正規化されるため、コメントを保持する道具や書式を保つ構文木を使います。
- コマンドラインで完結する、JSONやYAMLなどの読み取りや変換。
  `prefer-jq`と`prefer-yq`に従って、`jq`や`yq`を使います。
  このスキルが扱うのは、プログラムの中で変換を組み立てる場合です。
- プログラムの中でも、1回だけの切り出しや形の判定。
  パーサで足りるので、木までは作りません。
- 入力が巨大で、流れのまま処理する必要がある場合。
  木を全部持つ形はメモリの面で不利になります。
