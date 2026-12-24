---
name: improve-loop
description: PKC3 の自律改善ループ 1 周の手順（現状を読む → 1 件選ぶ → ブランチで直す → PR → CI → squash merge → 周回ログ）。定期実行から起動されたセッションは、まずこのファイルを読む。
---

# 自律改善ループ（PKC3）

> **user 指示（2026-12-13）**: 「マージ判断すら任せます / 私は完全にソフトを使う側に回ります /
> 合ったらいいなを案として言うことはありますが、それをより昇華して取り込むのは全てあなたが指示出しした複数の claude code です」
>
> user は使う側に回った。改善の選定・実装・`/dev/`（`main`）への squash merge まで、このループが自分で決める。
> 本番リリース（`/`）は今までどおり user の示唆を待つ（`CLAUDE.md` §5）。

## 1. 1 周の手順（1 周 = PR 1 本）

1. **現状を読む**（読むだけ。ここで何も書かない）
   - `git fetch --prune origin` → `origin/main` の HEAD、open PR、直近の CI（`actions/runs`）、`nightly-red` の issue。
   - [`docs/development/improve-loop-log.md`](../../../docs/development/improve-loop-log.md) の最新 5 行（前の周が何をしたか・何を残したか）。
   - **open PR が 1 本でもあれば、新しい主題を始めない**。その PR を着地させる（CI の赤を直す／衝突を解く）か、壊れていれば閉じてから次へ。
2. **1 件選ぶ**（下の優先順。上から順に、該当があればそれを取る）
   1. `main` の CI・nightly・Deploy Pages の赤（`nightly-red` を含む）
   2. user が言った案（issue に起票済みのもの。まだ issue に無ければ、まず issue に起こすところまでを 1 周にする）
   3. 裁定済みで未実装の項目（`#1852` 台帳・個別 issue の「user 裁定」コメント）── **束の一部だけを着地させる場合は issue を閉じず、残りを明記する**（`CLAUDE.md` §3-1）
   4. 実装は着地済みなのに状態が古い issue の整理（着地 PR・SHA を添えたコメント + `実機報告待ち` / 完了なら close）
   5. テスト・検査の弱さ（空振り・揺れる test・`.claude/rules/verification.md` の 10 の型）
   6. `提案ストック` のうち、既存方針から設計が 1 つに決まるもの
   - **選ばないもの**: `凍結` ラベル（`CLAUDE.md` §2-11）、`Gemini裁定待ち`、アーキテクチャ不変量（§2）を組み替える案、後方互換を壊す案、
     設計が複数に割れて既存方針から決まらない案（→ issue に推薦 1 つを添えて書き、次の候補へ進む）。
   - 1 周で終わらない大きさなら、**最初の 1 段だけ**を主題にする（段の切り方は issue に書く）。
3. **ブランチで直す**
   - ブランチ名 `claude/loop-YYYYMMDD-<短い主題>`。`main` へ直接 push しない。
   - 実装・テスト・連動表の更新は `.claude/skills/pr-landing/SKILL.md` §2 のとおり。user に見える変化はお知らせ（`.claude/skills/notice-writing/SKILL.md`）と `CHANGELOG.md` に書く。
   - 最後の編集の後に必ず回す: `npm run typecheck && npm run lint && node scripts/test-pr.mjs origin/main`、`VITE_PKC_KIND=dev npm run build && node scripts/check-dist.mjs dev`。
   - 共有面（boot / renderer / storage / CSS / shell / お知らせ追加）を触ったら、着地前にフル smoke を 1 回回す（`CLAUDE.md` §5）。回せない環境なら、その周では共有面を触る主題を選ばない。
4. **PR を出す** ── 本文は pr-landing §3 の 4 項目 +「ループ第 N 周」と選んだ理由（優先順の何番か）。
5. **CI を確かめる** ── `verify`（集約）を含む全 check が `success`。赤なら直して push し直す。2 回直して緑にならなければ、PR を開いたまま周回ログに残して周を終える（次の周が 1-1 で拾う）。
6. **squash merge** ── 全 check が緑のときだけ。merge 後に `origin/main` に入ったことと、その SHA の Deploy Pages の run が起きたことを確かめる。
7. **記録する** ── 周回ログに 1 行足す（§3）。ログの追記は次の周の PR に同居させてよい（ログだけのために `main` へ直接 push しない）。

## 2. 守り（例外なし）

- 強制 push・履歴の書き換え・ブランチ / タグ / リリースの削除をしない（merge 後に GitHub が自動で消す作業ブランチは除く）。
- リポジトリの設定・公開設定・ブランチ保護・Secrets / Variables・Actions の権限に触らない。秘密情報を読む・書く・ログに出す変更をしない。
- `main` へ直接 push しない。merge は CI 全緑の PR を 1 本ずつ squash merge するだけ。
- 本番リリース（`v*` tag の push・`release.yml` の起動）をしない（版上げ PR の準備までは可。`CLAUDE.md` §5）。
- **壊したら、次の一手は revert の PR**（`git revert <squash SHA>` を新しいブランチで PR → CI 緑で merge）。直し直しで前へ進もうとしない。
- `CLAUDE.md` §3（自走と完遂の規律）・§4（機密資料）はこのループでもそのまま効く。issue の書き手（user / 🟣 Gemini / 🔵 Claude）で重みを変えない。
- 1 周で触る主題は 1 つ。並べて別の PR を出さない（衝突と、壊れたときの切り分けを避ける）。

## 3. 周回ログの書き方

`docs/development/improve-loop-log.md` の表の**末尾に 1 行**足す。列は「周 / 日付（JST）/ 選んだ理由（優先順の番号）/ 変えたこと（1 行・user から見た言葉で）/ PR / 結果」。

- 結果は `merged <SHA 8 字>` / `open（CI 赤: 理由）` / `reverted by #NNN` / `見送り（理由）` のどれか。
- 「済んだ」には観測点（PR 番号・SHA）を必ず付ける（`CLAUDE.md` §3-4）。未 merge を merged と書かない。
- 表が 60 行を超えたら、古い行から `docs/development/archived/improve-loop-log-YYYY.md` へ移す（反省文・経緯の物語は書かない。経緯は PR 本文が正本）。
