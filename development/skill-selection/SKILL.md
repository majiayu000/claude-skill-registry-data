---
name: skill-selection
description: projectの初期化や再整備で、どのAgent Skillを導入するかを決める時に使用する。必要な能力を判定し、aude-skillsの能力一覧と候補記録、さらに外部の探索から候補を評価して、能力ごとに担当を決め、project-localに導入してlockと採否を記録する。
keywords:
  - install skills
  - add skill
  - agent skills
  - skill setup
  - which skills
metadata:
  requires-skills: system-quality
---

# Skill Selection

Skillの導入を「良さそうなものを足す」作業にしない。目的は、projectに必要な能力ごとに、衝突しない担当を1つずつ決めることである。

## Skillの誘導と実行上の強制を区別する

Skillは判断と作業を支援する指示であり、遵守や品質を強制する境界ではない。実成果物の制約と受理経路は別に成立させる。「当てはまるかもしれないから使う」ものではない。

- 発火する場面が明確で、その場面に**ちょうど当てはまる**Skillだけを採用する。少しでも関係しそうなら起動する、という広いtriggerのSkillは採らない。
- 手順の量は、防ぐ失敗の大きさに比例させる。短い作業を長い儀式に変えるSkill（小さな修正にも毎回TDDや対話式のbrainstormingを強制するもの等）は採らないか、条件を絞った起動にする。
- 良いSkillは、防ぐ失敗の型と、その場面でだけ効く判断基準を短く持つ。一般的な心得の網羅は、agentが既定でできることの繰り返しになりやすい。

aude-skillsには、選定の材料となる2つの表がある。

- [`catalog/capabilities.tsv`](https://github.com/rebuildup/aude-skills/blob/main/catalog/capabilities.tsv) — 能力の一覧。`scope` が `single` の能力は担当を1つに絞り、`multi` は併用してよい。`needed_when` はその能力が必要になる条件。
- [`catalog/candidates.tsv`](https://github.com/rebuildup/aude-skills/blob/main/catalog/candidates.tsv) — 評価済みの候補記録。許可リストではない。前回までの評価結果をまとめたキャッシュであり、記録にないSkillも探索して評価してよい。

全体品質の設計・維持には [system-quality](https://github.com/rebuildup/aude-skills/blob/main/skills/system-quality/SKILL.md) を選定する。必要な参照とscriptsも配布物として確認し、Skillの名前が存在することを能力成立と扱わない。

## 1. 必要な能力を判定する

repositoryの実際の状態から、各能力の `needed_when` が成り立つかを判定する。たとえば、Cloudflareの設定があるか、test基盤があるか、日本語の文書があるか、などである。

一覧にない能力が必要なら、その能力を行として追加する候補にする（§6）。

**コード品質の基本能力**: コードがある、またはコードを生成・変更するprojectでは、リネーム依頼がなくても [`code-naming`](https://github.com/rebuildup/aude-skills/blob/main/skills/code-naming/SKILL.md) を選定し、[`system-quality`](https://github.com/rebuildup/aude-skills/blob/main/skills/system-quality/SKILL.md) と役割分担する（Skill導入だけで品質成立と扱わない）。

**領域別の優先候補**: Web（`web-platform` / [`modern-web-guidance`](https://github.com/GoogleChrome/modern-web-guidance/blob/4dd9683/skills/modern-web-guidance/SKILL.md)）、Lean 4（`lean4-proof` / [`mathlib-build`](https://github.com/leanprover/skills/blob/7d3da028/skills/mathlib-build/SKILL.md)）、視覚・UI設計およびレビュー（`visual-design-foundation`・`visual-design`・`visual-composition-audit`・[`visual-review`](https://github.com/rebuildup/design-skills/blob/v0.7.0/skills/visual-review/SKILL.md)・`functional-ui-review` は別能力として分離）の判定条件と昇格境界は [領域別候補とカタログ詳細](references/domain-candidates.md) を参照する。単にUIを変更しただけで毎ticketに全画面・実機レビューを追加せず、未release・未実測の候補（例: [`functional-aesthetics-review`](https://github.com/rebuildup/design-skills/blob/118efc77f/skills/functional-aesthetics-review/SKILL.md)）を `default` や検証済みとして扱わない。

## 2. 候補を集める

能力ごとに、次の順で候補を集める。

1. projectに既にあるSkill（project-localの `skills/` や導入済みのもの）
2. [`candidates.tsv`](https://github.com/rebuildup/aude-skills/blob/main/catalog/candidates.tsv) で `default` の候補
3. [`candidates.tsv`](https://github.com/rebuildup/aude-skills/blob/main/catalog/candidates.tsv) の `alternative` の候補
4. 外部の探索（`bunx skills find`、skills.sh、公式vendorのrepository、frameworkの公式docs）。候補repositoryの中身は `bunx skills add <source> --list` で確認できる

記録の `reviewed_on` が古い、または `review_depth` が `listed` / `skimmed` にとどまる候補は、その場で中身を読んでから判断する。記録は判断を省略する根拠にならない。

## 3. 評価する

候補は中身を読んで評価する。descriptionだけで採用しない。

- **担当が重ならないか**：同じ `single` 能力に担当がすでにいれば、置き換えるか見送るかを決める。2つを併用しない。重なったSkillは、互いの指示を打ち消しあうか、片方が無視されるためである。
- **routerではないか**：「応答の前に必ずSkillを確認せよ」「このpackのplaybookに従え」のように入口を握るSkillは導入しない。入口はprojectのroot contractだけが持つ。pack内の個別Skillは部品として使える。[`modern-web-guidance`](https://github.com/GoogleChrome/modern-web-guidance/blob/4dd9683/skills/modern-web-guidance/SKILL.md) のWeb領域の指示を汎用routerとして流用しない。
- **前提が合うか**：特定のIDE・plugin・pack固有の設定を前提にしていないか。userの承認待ちで自律実行を止めないか。
- **出所と条件**：maintainer、license、更新状況、外部への通信やcommand実行の有無を確認する。licenseが再配布を禁じるSkillは、repositoryへcopyしない。
- **triggerの精度**：descriptionが、起動すべき場面とそうでない場面を区別できるか。他のSkillのdescriptionと同じ場面を奪い合わないか。
- **費用**：常時読まれる量と、起動時に読む量。防ぐ失敗に比べて重すぎないか。

迷う場合は、同じtaskをSkillあり・なしで実行して比べる（[`policy-evaluation`](https://github.com/rebuildup/aude-skills/blob/main/skills/policy-evaluation/SKILL.md) の比較評価）。

## 4. 導入する

frontmatterの `metadata.requires-skills`（空白区切りSkill名）を確認し、推移的な依存も同じ導入で解決する。Skill名だけが一致する未評価の別実装を依存充足とみなさない。aude-skillsの設計・判断・品質・評価・選定Skillには[system-quality](https://github.com/rebuildup/aude-skills/blob/main/skills/system-quality/SKILL.md)が必要。例: `bunx skills add rebuildup/aude-skills --skill engineering-decisions system-quality code-naming --copy`。導入後に実fileと参照先を確認し、missing dependencyを完了にしない。Skill間・文書への明示参照には[標準Markdownリンク](https://github.com/rebuildup/aude-skills/blob/main/docs/specs/standard-document-references.md)を使い、同じ版の導入済み正本があれば優先する。

- project-localに入れる。`--global` は使わない。
- packを丸ごと入れず、`bunx skills add <source> --skill <name>` で個別に入れる。Web向け例: `bunx skills add GoogleChrome/modern-web-guidance --skill modern-web-guidance --copy`（revision・license・ブラウザ対応方針を確認）。
- `--copy` で導入し、導入されたSkillのfileと `skills-lock.json` を両方commitする。`skills-lock.json` だけでは再現にならないためである。2026-10時点の `skills experimental_install` は、lockの `computedHash` と照合せずに配布元の現在の内容を取得し、導入先も `.agents/skills/` に固定される。
- 更新は `bunx skills update` で行い、Skill fileのdiffをPRで確認してから取り込む。配布元の変更を、確認せずに取り込まないためである。
- `rebuildup/project-init` の旧名がlockに残る場合は、[移行記録 #212](https://github.com/rebuildup/aude-skills/issues/212) を参照する。`skills update` でsourceが変わるとは限らない。採用済みのSkillとrevisionを確認し、新URLから対象のSkillを `--copy` で再導入する。同じrevisionを再現できない場合や内容差分が出る場合は、採用判断を記録してから取り込む。
- 導入した複製は直接編集せず、内容が `skills-lock.json` の `computedHash`（v1 / v2 の仕様は [domain-candidates.md](references/domain-candidates.md)）と一致し続ける状態を `vendored-skills-contract.mts` 同等のgateで検証する。修正は正本へPRを出す。
- 配布元がtagを付けているなら、`https://github.com/<owner>/<repo>/tree/<tag>` で導入してlockの `ref` をtagに固定する。commit SHAは `ref` に使えない。
- licenseが再配布を禁じるSkillはcommitしない。`skills-lock.json` にだけ記録し、必要な環境で導入する。
- `disable-model-invocation: true` のSkill（[`candidates.tsv`](https://github.com/rebuildup/aude-skills/blob/main/catalog/candidates.tsv) の `invocation` が `manual`）は、agentが自動では起動しない。採用する場合は、root contractの能力表に「この場面ではこのpathを読む」と明記する。

## 5. root contractへ反映する

root contractのSkill一覧は、能力ごとの担当表として書く。コードがあるprojectでは、実装・追加・変更開始時に [`code-naming`](https://github.com/rebuildup/aude-skills/blob/main/skills/code-naming/SKILL.md) と [`system-quality`](https://github.com/rebuildup/aude-skills/blob/main/skills/system-quality/SKILL.md) へ辿れる短い導線を置く。詳細はrootへコピーしない。採用したSkillの名前、使う場面、手動起動ならそのpathを並べる。外部Skillも自作Skillも同じ表に載せる。

見送った候補や除外したrouterは、root contractに書かない。理由はproject内の決定記録（ADR等）に残す。

## 6. 知見を還元する

project固有でない評価結果は、aude-skillsの `catalog/` へ戻す。

- 新しく評価した候補や、採否を変えた候補は [`candidates.tsv`](https://github.com/rebuildup/aude-skills/blob/main/catalog/candidates.tsv) を更新する。`reviewed_rev` と `reviewed_on` は、実際に読んだrevisionと日付にする。
- 新しい能力が必要になったら [`capabilities.tsv`](https://github.com/rebuildup/aude-skills/blob/main/catalog/capabilities.tsv) に行を足す。
- 変更はaude-skillsへのPRとして出す。採用中のprojectから直接書き換えない。

## 記録の値

[`candidates.tsv`](https://github.com/rebuildup/aude-skills/blob/main/catalog/candidates.tsv) の `status` / `review_depth` / `invocation` / `*` の定義は [領域別候補とカタログ詳細](references/domain-candidates.md) を参照する。
