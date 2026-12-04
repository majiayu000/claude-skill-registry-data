---
name: resource-efficiency
description: ディスク・CPU・ネットワーク・時間の浪費を、必要な価値・品質・再現性・変更保全を維持したまま削減する判断原則。大容量パス・ビルド成果物・worktree・開発ツールキャッシュ・長時間ジョブ・SSH/接続・生成物/メディアの整理や、無駄な再ビルド・重複検証・不要な常駐の削減を検討する時に使用する。Resource Utility等の特定ツールの導入を前提としない。
---

# Resource Efficiency

Layer: **Practice**（判断原則。特定ツールや製品の操作手順ではない）

## Purpose

リソース削減それ自体が目的ではない。**必要な価値・品質・再現性・変更保全を維持したまま、構成をより効率的に選ぶための観点**を提供する。Design / Operate / Recover / Complete の全段階で、「何を作るか・どう動かすか・どう戻すか・どう閉じるか」の各判断に効率の観点を加える。

「とりあえず消す」「とりあえず全部ビルドする」「とりあえず再試行する」は、このSkillが防ぐ既定動作である。

## Core workflow

リソース関連の依頼（容量逼迫、大容量パスの指摘、遅いビルド、散らかったworktree等）を受けたら、次の順で進める。

1. **観測**: 対象の実サイズ・使用中プロセス・最終更新・参照元を確認する。推測でサイズや所有者を断定しない。観測手段は環境にあるものでよい（`du`/`df`、OS標準のプロセス/ハンドル確認、プロジェクトの既存計測）。
2. **保護対象の特定**: 未コミット変更、未追跡ファイル、進行中の成果物、他者/他セッションが使用中のもの、再生成に高いコストがかかるものを先に列挙する。保護対象が不明なら調査を優先し、削除・停止を先送りする。
3. **改善方法の選択**: `references/` の該当分野を読み、各手法の適用条件・副作用・再生成コスト・適用禁止条件と状況を照合する。複数候補は保全リスクと再生成コストで比較する。
4. **実行**: 可逆な操作を優先する。削除より退避・無効化・スケジュール変更を選べる場面ではそちらを選ぶ。外部プロセスの停止・他者のファイル操作・Git履歴操作は、このSkill単体では実行しない（対象プロジェクトの権限境界に従う）。
5. **効果確認**: 実行前後でサイズ・時間・成功率など観測可能な指標を比較する。改善を確認できない変更は元に戻すか、根拠を記録して残す。

## Knowledge map

状況に応じて必要な reference だけを読む。全件通読は不要。

| 状況 | Reference |
| --- | --- |
| `target/`、`node_modules/`、ビルドキャッシュ、sccache等 | [`references/build-artifacts.md`](references/build-artifacts.md) |
| worktreeの滞留、ディスク圧迫、未コミット変更のあるworktree | [`references/git-worktrees.md`](references/git-worktrees.md) |
| mise/toolchain、依存の重複、キャッシュ設定、開発サーバー | [`references/dev-tools.md`](references/dev-tools.md) |
| 長時間ビルド/テスト/CI、並列数、タイムアウト、再試行 | [`references/compute-time.md`](references/compute-time.md) |
| SSH接続、ポート占有、プロキシ、リモート転送、大容量ダウンロード | [`references/connectivity.md`](references/connectivity.md) |
| 画像/動画/ログ/証跡ファイル、配信用と原本の混在 | [`references/generated-media.md`](references/generated-media.md) |

## Boundaries

- **worktreeのライフサイクル操作**（作成・切替・frontend）の正本は [`worktree-workflow`](https://github.com/rebuildup/aude-skills/blob/main/skills/worktree-workflow/SKILL.md)。このSkillはworktreeの*容量・残置・削除安全性*の判断だけを扱い、操作手順はそちらへ譲る。
- **検証の十分性・gate・CI構成**の正本は [`quality-gate`](https://github.com/rebuildup/aude-skills/blob/main/skills/quality-gate/SKILL.md)。このSkillの「重複検証削減」はリソース観点の補助であり、検証を省く根拠にしない。
- **secret・認証情報の扱い**は [`secrets-management`](https://github.com/rebuildup/aude-skills/blob/main/skills/secrets-management/SKILL.md) / [security-audit](https://github.com/rebuildup/aude-skills/blob/main/skills/security-audit/SKILL.md) / [security-maintenance](https://github.com/rebuildup/aude-skills/blob/main/skills/security-maintenance/SKILL.md) の領域。このSkillの知識を理由に認証設定を緩めない。
- **Resource Utility（`res`）等の計測ツール固有の操作**は対象プロジェクト側ドキュメントが正本。このSkillはツール非依存の原則だけを持ち、ツールの導入を要求しない。
- 観測していない「きっと大きいはず」の対象に対して削除・停止を提案しない。

## Anti-cases

- 未確認のまま `cargo clean` / `rm -rf` / プロセスkillを提案する
- 「再生成できる」を根拠に、再生成コスト（時間・ネットワーク・認証）を見積もらず削除する
- 進行中のエージェント/CIが使用中のworktree・ポート・キャッシュを対象にする
- 効果を測らず「すっきりした」だけで完了とする
