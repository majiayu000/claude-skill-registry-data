---
name: non-vacuous-check
description: Make sure a passing check actually inspected something. A check that scans zero targets, reads a file other than the one really used, runs where the real files are not visible, or uses inputs that cannot tell a right implementation from a wrong one passes while guaranteeing nothing. Assert that the scanned set is non-empty before checking each element, select the checked target with the same logic that selects what is actually read, include the inputs that decide the judgment, and break the target on purpose to confirm that the check fails. Use when writing or reviewing tests, CI checks, linters, scans over manifests or file lists, or validation of generated output.
user-invocable: false
---

# 通っていても何も見ていない検査を作らない

検査が通ったことは、検査が対象を見たことを意味しません。
走査する対象が0件だったり、実際に使われるものとは別のものを読んでいたりすると、
検査は何も確かめないまま通ります。
通っている検査は疑われないので、守られていないことに誰も気付かないまま残ります。

テスト、CIのチェック、リンタ、マニフェストやファイルの一覧の走査、生成物の検証を書く時は、
その検査が対象を実際に見ていることを、検査の書き方で保証してください。

失敗するテストを恒真式やskipに変えるような、検査の意味を意図して失わせる変更は、`test`スキルが扱います。
ここで扱うのは、意図していないのに最初から何も見ていない検査です。

## 走査する対象が空でないことを先に確かめる

全ての要素が条件を満たす、重複が無い、といった形の検査は、対象が空なら必ず通ります。
絞り込みの条件が古くなった、ディレクトリを移した、globが1件も一致しなくなった、
といった変化で対象が消えても、検査は通ったままです。

```typescript
import assert from "node:assert/strict";
import { test } from "node:test";

// 対象が0件でも通ります。`kind`の値が変わって何も一致しなくなっても気付けません。
test("参照は全て出典を持つ", () => {
  const references = entries.filter((entry) => entry.kind === "reference");
  assert.ok(references.every((entry) => entry.source !== undefined));
});
```

走査する検査は、対象を先に絞り、空でないことを確かめてから、個別の条件を見てください。

```typescript
test("参照は全て出典を持つ", () => {
  const references = entries.filter((entry) => entry.kind === "reference");
  assert.notEqual(references.length, 0, "参照が1件も見つかりません");
  assert.ok(references.every((entry) => entry.source !== undefined));
});
```

違反を探して0件なら通す検査も同じです。
走査するファイルなどの対象が0件になっていても、違反が無いのと区別が付きません。
この形の検査でも、走査した対象が空でないことを先に確かめてください。

違反を探す検査は、探すパターンがどこにも一致しなくなっていても通ります。
対象が空でないことを確かめるだけでは、こちらは防げません。
違反を含むと分かっている入力を与えて、検出されることを確かめる検査も並べてください。

### 件数まで固定するか

空でないことの確認を基本にします。

件数まで固定するのは、対象が決まった集合で、増減そのものが検出したい変化である時だけです。
対応する環境の一覧や、公開しているコマンドの一覧が当たります。

対象を足すたびに書き直す数は固定しません。
書き直しを忘れると、検査したい内容とは関係なく落ちます。
それが続くと、中身を見ずに数だけを合わせるようになり、減ってはいけないものが減った時にも数を合わせて通してしまいます。

一部が漏れることを検出したい時は、数の代わりに、対象に含まれるはずの具体的な要素を名前で確かめます。

## 実際に読まれるものを検査する

複数の候補から1つを選んで読む処理があると、検査が読まれない側を見ていても通ります。
上書き用のファイルがあればそちらを読む、設定を優先順位の順に探す、といった処理です。

検査の対象は、実行時に読むものを選ぶのと同じ処理で選んでください。
選び方を検査の側に書き写すと、片方だけが変わった時に、検査は読まれないものを見続けます。

読まれないものまで走査する形にもしません。
使われないファイルの問題で、正常な組み合わせを落とすことになるためです。

テストでは、両方向の組み合わせで読み先を固定します。
読まれる側だけに問題がある入力では落ち、読まれない側だけに問題がある入力では通ることを確かめます。
上書きが無い時のように、選ぶ処理がもう一方へ進む入力でも、進んだ先が読まれることを確かめます。

```typescript
// 実行時に読む本文を選ぶ関数です。`brokenLinks`もこの関数で対象を選びます。
const selectBody = (skill: Skill): string => skill.override ?? skill.base;

test("読まれる本文のリンク切れを検出する", () => {
  const skill: Skill = { base: "リンクなし", override: "[詳細](missing.md)" };
  assert.deepEqual(brokenLinks(skill), ["missing.md"]);
});

test("読まれない本文のリンク切れは指摘しない", () => {
  const skill: Skill = { base: "[詳細](missing.md)", override: "リンクなし" };
  assert.deepEqual(brokenLinks(skill), []);
});

test("上書きが無ければ元の本文のリンク切れを検出する", () => {
  const skill: Skill = { base: "[詳細](missing.md)" };
  assert.deepEqual(brokenLinks(skill), ["missing.md"]);
});
```

どちらの本文にも正しいリンクだけを書いたテストでは、読み先を固定できません。
`brokenLinks`が`base`だけを見ていても、両方を見ていても通るためです。

上書きがある入力だけでも足りません。
`brokenLinks`が`override`だけを見て`base`を一度も読まなくても通るためです。

## 実ファイルが見える場所に検査を置く

テストがサンドボックスやビルド環境の中で動くと、リポジトリの実ファイルや生成物が見えないことがあります。
見えないまま走査すると、対象が0件になって通ります。

実ファイルを相手にする検査を書く前に、その検査が動く環境から対象が見えるかを確かめてください。

見えない場合は、対象が見える所へ検査を移します。
生成器が出力の前に自分で検査して失敗する形や、リポジトリ全体を入力に取る統合チェックが候補です。

どこにも置けない場合は、どの範囲が検査されていないかを、コメントや文書に書きます。
書かずにおくと、隣の検査が通っていることから、その範囲も守られていると読み取られるためです。

## 判定の要になる入力を含める

入力の選び方によっては、実装が誤っていても検査は通ります。
候補が1つしかない入力だけでは、最長一致や優先順位のような、複数の候補から選ぶ規則を固定できません。
選び方を逆にしても、全ての検査が通ったままになります。

規則が結果を分ける入力を含めてください。
候補が複数になる入力や、境界の値や、順序を入れ替えた入力です。

## 壊して落ちることを確かめる

検査を足したら、対象を一時的に壊して、検査が実際に落ちることを確かめてください。
ここまでの注意を守って書いたつもりでも、見落としは落としてみるまで分からないためです。

- 走査する対象を空にする。
- 読み先を別のファイルにずらす。
- 違反を1件足す。
- 実装の判定を逆にする。

壊し方はそれぞれ別の見落としを確かめるので、当てはまるものを全て試します。
落ちなければ、その壊れ方を検査は検出できていません。
違反を1件足せば落ちる検査でも、空でないことの確認が無ければ、対象を空にした時には落ちません。

確かめた後は、壊した変更を元に戻します。
