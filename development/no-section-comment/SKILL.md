---
name: no-section-comment
description: Do not divide a file or a function into sections with separator comments such as `// ---- main step ----`. Split the code into functions or modules instead, and let their names mark the boundaries. Use when writing or reviewing code in any language that is long enough to tempt separator or heading comments, or when deciding how to split a long file or function.
user-invocable: false
---

# 区切りのコメントではなく関数やモジュールに分ける

1つのファイルや関数の中を、
`// ---- main step ----`のような区切りのコメントで分けないでください。
区切りたいまとまりごとに関数やモジュールに分けて、
その名前で区切りを表します。

区切りのコメントは、コードの構造と食い違っても検査されないためです。
書き換えを重ねるうちに、区切りの下に別の役割の処理が紛れ込んだり、
前の区切りで作った変数を後の区切りがいつの間にか使っていたりしても、
気付く手段がありません。
関数やモジュールの境目は、呼び出しの関係としてコードに残ります。
まとまりの間で受け渡す値は引数と戻り値に現れ、
どこから使われているのかも参照を辿って確かめられます。

区切りのコメントが要るほど長いなら、
その区切りがそのまま関数やモジュールの境目の候補です。
区切りのコメントに書こうとした見出しは、
切り出す関数やモジュールの名前の候補になります。
名前の付け方は[programming-tasuke:naming-rule](../naming-rule/SKILL.md)に従います。

## 関数の中の区切り

長い関数の中を区切りのコメントで分けたくなったら、
それぞれのまとまりを小さな関数に切り出します。
元の関数は、切り出した関数を呼び出す流れだけを書きます。

```typescript
// 避ける
async function reportDuration(logPath: string): Promise<void> {
  // ---- 記録を読む ----
  const text = await readFile(logPath, "utf8");
  const durations = text.trim().split("\n").map(Number);

  // ---- 集計する ----
  const total = durations.reduce((sum, duration) => sum + duration, 0);
  const mean = total / durations.length;

  // ---- 結果を表示する ----
  console.log(`total: ${total}ms`);
  console.log(`mean: ${mean}ms`);
}

// 使う
async function reportDuration(logPath: string): Promise<void> {
  const durations = await readDuration(logPath);
  const summary = summarize(durations);
  printSummary(summary);
}
```

## ファイルの中の区切り

1つのファイルの中を区切りのコメントで分けたくなったら、
それぞれのまとまりを別のモジュールに分けます。
言語ごとのスキルにモジュールの分け方の規約があれば、それに従います。

例えばGitHub Actionsのアクションで、
1つの入口のファイルがmain stepとpost stepの両方として起動される場合です。
main step、post step、バックグラウンドで動かす処理を、
1つのファイルに書いて区切りのコメントで分けるのではなく、
役割ごとのモジュールに分けます。
入口のファイルには、どれとして起動されたかを見て、
それぞれのモジュールの関数を呼び分ける処理だけを残します。

```typescript
// index.ts
import { getState, saveState } from "@actions/core";
import { post } from "./post.ts";
import { setup } from "./setup.ts";

if (getState("isPost") === "true") {
  await post();
} else {
  // post stepとして起動されたときに見分けられるように、main stepで印を保存します。
  saveState("isPost", "true");
  await setup();
}
```

## 対象外

区切りではない、処理の理由や前提を説明するコメントは対象外です。
区切りを関数やモジュールに置き換えるときも、
そのようなコメントは消さずに、切り出した先へ持っていきます。

関数やモジュールに分けられないファイルも対象外です。
例えば`.gitignore`では、
[programming-tasuke:generate-gitignore](../generate-gitignore/SKILL.md)の通り、
テンプレートの境目に見出しのコメントを置きます。

言語やツールが読み取る決まった形の見出しのコメントも対象外です。
例えばEmacs Lispのパッケージの`;;; Commentary:`や`;;; Code:`は、そのまま書きます。
