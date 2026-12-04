---
name: ci-warning-sweep
description: 成功している(緑の)CI が静かに出す警告を、期間を決めて漏れなく掃き出し(annotation とログ本文の両方)、種類ごとに「起票・既存 Issue へ追記・説明のみ」を裁定して Issue にする手順。CI の警告を調べて・緑なのに警告・サイレントな警告・Actions の warning を棚卸し・CI のログを全部見て・notice で飛ばしている・将来エラーになる非推奨、といった文脈で使う。silent warning in green CI, audit workflow logs for warnings, deprecation notices in successful runs、といった英語の文脈でも使う。`github-audit annotations` は既定ブランチの最新 run の `warning` annotation だけを読み、ログ本文・`notice`・PR の run は見えないので、その穴を手で埋める手順である(#1787 で道具の方針が決まるまでの暫定)。赤い CI の原因調査・所要時間の測定(gate-health)・複数リポジトリの設定の drift(github-audit-triage)には使わない。
---

成功した CI の警告は、赤にならないため誰も読まない。放置すると、将来エラーになる非推奨(#1784)、
緑のまま飛ばされる処理(#1782)、検査の効いていない step(#1783)が静かに溜まる。この手順では、
**期間を決めて読む範囲の漏れをなくした上で、種類ごとに裁定して起票する**。

設計の理由・既存手段との関係・昇格の条件は `docs/agents/ci-warning-sweep.md` を参照。
クエリと正規化の関数の実物は、同じディレクトリの `queries.md` にある。

## 1. 範囲を決める

- 期間は、本人の指定がなければ直近 7 日とする。**境界は `date -u` で取得した UTC で書く**(JST の深夜は日付がずれる)。
- 対象は `gh workflow list -R OWNER/REPO --all` の全 workflow とする。`schedule`・`issues`・`pull_request`・`push` のイベントを区別する。
- 範囲の宣言(期間・workflow・イベント)は、最初に 1 行で本人に伝える。

## 2. run を列挙する

`gh run list -R OWNER/REPO --created A..B --limit 1000 --json databaseId,workflowName,conclusion,event,headSha,createdAt --jq 'group_by(...)'`
で、workflow・日・イベントごとの件数と、代表 run の id を取得する。**`gh` は単体で呼ぶ**(`|`・`;`・ループ・`>` で連結すると
sandbox 内に残って認証に失敗する。#1164)。集計は `--jq` に任せる。

## 3. annotation を全数読む

annotation は 3 レベル(`warning`・`notice`・`failure`)ある。**`warning` だけでなく `notice` まで読む**(`notice` + `exit 0` の「飛ばし」は
緑のまま通る)。`failure` は、意図して赤を出す検査(fixture)かどうかを分けて読む。

- main の履歴は、GraphQL で `history(since:…)` の全コミットを 1 回で取得する。
- PR の run は、**10 PR ずつカーソルで刻む**。大きい入れ子は部分的に null を返し、`gh` が終了コード 1 で生 JSON を出力する。
- `checkSuites` は **`filterBy:{appId:15368}`**(GitHub Actions)で絞る。絞らないと、check を持たない App の suite が先頭を埋めて結果が空になる。
- まず `annotations.totalCount` で数え、0 でないものだけ `nodes{annotationLevel message}` を読む。

## 4. ログ本文を掃き出す

annotation に出ない警告は、ログ本文にのみ存在する。

1. workflow ごとに、**日ごとに 1 本以上**の成功した run(main の push・PR・schedule・issues を含む)の全ログを `gh run view <id> --log` で取得する。
   出力が大きいとファイルに保存される。そのパスを以降の grep で使う(`gh` の出力を `|` に流さない)。
2. 警告らしい行(`warn`・`deprecat`・`##[error]`・`##[notice]`・`error:`・`not found`・`failed to`・`missing`・`unexpected` など)を抽出し、
   数値・ハッシュ・ホスト名を取り除いて**種類**に分類する(`queries.md` の関数)。
3. 初日の種類の集合を基準にし、他の日は `comm -13` で**基準にない種類だけ**を出力する。
4. 新しい種類が 0 になったら収束とする。増え続ける workflow は、走査した run 数を報告に書く。
5. 件数の多い警告は、**いつから出ているか**を日ごとの出現数で特定する(混入した PR が分かる)。

## 5. 種類ごとに裁定する

| 処分 | 条件 |
|---|---|
| 起票 | 将来エラーになる・検査の穴・毎回出て他の警告を埋める・緑のまま処理が飛ぶ |
| 既存 Issue へ追記 | 同じ根の open な Issue がある(`gh issue list --state all --search …` で確かめる) |
| 説明のみ | 意図した出力(壊した fixture)・想定内の動作・上流の依存・一時的な障害・すでに解消済み |

**起票する種類は、書く前に一次情報で裏取りする**。

- 直し方は、手元で実測する。`-D warnings` で赤になるか、移行先の形式でキーの形が変わらないかを実際に回す
  (`nix` などデーモンに触れる問い合わせは sandbox の外で、読み取りだけを承認を得て実行する)。
- 原因を特定できなければ、「未確認」と書く。手元で再現しない警告は、再現しなかった回数も書く。
- 直す案は、推奨を 1 つにする。他リポジトリが呼ぶ共有部品を変える案は、影響範囲を「未確認」として Issue に書く。

「説明のみ」にした種類は、理由を 1 行ずつ報告に残す(読んだことの証跡になる)。

## 6. 起票する

- 本文は 5 要素とする: 見つけた場所(run URL・取得日・件数)・警告の原文(逐語)・なぜ緑のまま通るか・影響・直す案。
- scratchpad に Write で書き、`ja-polish <ファイル>` を通し、**差分を読む**(意味がずれたら元の文を直して通し直す)。
  `gh issue create -R OWNER/REPO --title … --label ci --label ball:agent --body-file <絶対パス>`。末尾に生成元の 1 行を入れる。
- 検出の穴そのもの(この手順で見つけた、どの検査にも見えない種類)は、個別の警告とは別の 1 件にまとめ、個別の Issue の番号を載せる。
- 起票したら `gh issue view <N> --json title,labels` で読み戻す。「起票した」と書くのは読み戻した後とする。作業ログに `worklog add found … --ref N` を 1 行書く。

## 7. 報告する

共有 AGENTS.md の末尾にある報告の骨格(結論・あなたの番・済んだこと・未確認)で書く。以下を含める。

- 起票した Issue の表(番号・内容・重さ)と、起票しなかった種類の理由。
- 抽出した範囲(期間・run 数・workflow 数)と、読まなかった範囲(「未確認」)。
