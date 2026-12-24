---
name: pr
description: Generate a GitHub pull request title and body from the current branch, then let the user review before creation in manual mode or create it without confirmation in auto mode. Use when the user wants to create a pull request.
argument-hint: "[manual|auto] [base]"
allowed-tools: >-
  Bash(konoka-pr-editor:*),
  Bash(prepare-editmsg:*),
  Bash(run-commit-msg-hook:*),
  Bash(show-editmsg:*),
  Bash(sync-and-push:*),
  Edit,
  Read,
  Skill(pr:pr-style),
  Write,
  mcp__github__actions_get,
  mcp__github__actions_list,
  mcp__github__create_pull_request,
  mcp__github__custom_properties_read,
  mcp__github__find_duplicate,
  mcp__github__get_automation,
  mcp__github__get_automation_revision,
  mcp__github__get_automations_configuration_for_repository,
  mcp__github__get_code_quality_finding,
  mcp__github__get_code_scanning_alert,
  mcp__github__get_commit,
  mcp__github__get_copilot_space,
  mcp__github__get_dependabot_alert,
  mcp__github__get_discussion,
  mcp__github__get_discussion_comments,
  mcp__github__get_file_blame,
  mcp__github__get_file_contents,
  mcp__github__get_gist,
  mcp__github__get_global_security_advisory,
  mcp__github__get_job_logs,
  mcp__github__get_label,
  mcp__github__get_latest_release,
  mcp__github__get_me,
  mcp__github__get_notification_details,
  mcp__github__get_release_by_tag,
  mcp__github__get_repository_tree,
  mcp__github__get_secret_scanning_alert,
  mcp__github__get_tag,
  mcp__github__get_team_members,
  mcp__github__get_teams,
  mcp__github__github_support_docs_search,
  mcp__github__issue_artifact_read,
  mcp__github__issue_dependency_read,
  mcp__github__issue_read,
  mcp__github__issue_write,
  mcp__github__list_automation_revisions,
  mcp__github__list_automations,
  mcp__github__list_available_automation_tools,
  mcp__github__list_available_automation_triggers,
  mcp__github__list_branches,
  mcp__github__list_code_scanning_alerts,
  mcp__github__list_commits,
  mcp__github__list_copilot_spaces,
  mcp__github__list_dependabot_alerts,
  mcp__github__list_discussion_categories,
  mcp__github__list_discussions,
  mcp__github__list_gists,
  mcp__github__list_global_security_advisories,
  mcp__github__list_issue_fields,
  mcp__github__list_issue_types,
  mcp__github__list_issues,
  mcp__github__list_label,
  mcp__github__list_notifications,
  mcp__github__list_org_repository_security_advisories,
  mcp__github__list_pull_requests,
  mcp__github__list_releases,
  mcp__github__list_repository_collaborators,
  mcp__github__list_repository_security_advisories,
  mcp__github__list_secret_scanning_alerts,
  mcp__github__list_starred_repositories,
  mcp__github__list_tags,
  mcp__github__projects_get,
  mcp__github__projects_list,
  mcp__github__pull_request_artifact_read,
  mcp__github__pull_request_read,
  mcp__github__repository_ruleset_read,
  mcp__github__search_code,
  mcp__github__search_commits,
  mcp__github__search_issues,
  mcp__github__search_orgs,
  mcp__github__search_pull_requests,
  mcp__github__search_repositories,
  mcp__github__search_users,
  mcp__github__ui_get,
  mcp__plugin_hm_github__actions_get,
  mcp__plugin_hm_github__actions_list,
  mcp__plugin_hm_github__create_pull_request,
  mcp__plugin_hm_github__custom_properties_read,
  mcp__plugin_hm_github__find_duplicate,
  mcp__plugin_hm_github__get_automation,
  mcp__plugin_hm_github__get_automation_revision,
  mcp__plugin_hm_github__get_automations_configuration_for_repository,
  mcp__plugin_hm_github__get_code_quality_finding,
  mcp__plugin_hm_github__get_code_scanning_alert,
  mcp__plugin_hm_github__get_commit,
  mcp__plugin_hm_github__get_copilot_space,
  mcp__plugin_hm_github__get_dependabot_alert,
  mcp__plugin_hm_github__get_discussion,
  mcp__plugin_hm_github__get_discussion_comments,
  mcp__plugin_hm_github__get_file_blame,
  mcp__plugin_hm_github__get_file_contents,
  mcp__plugin_hm_github__get_gist,
  mcp__plugin_hm_github__get_global_security_advisory,
  mcp__plugin_hm_github__get_job_logs,
  mcp__plugin_hm_github__get_label,
  mcp__plugin_hm_github__get_latest_release,
  mcp__plugin_hm_github__get_me,
  mcp__plugin_hm_github__get_notification_details,
  mcp__plugin_hm_github__get_release_by_tag,
  mcp__plugin_hm_github__get_repository_tree,
  mcp__plugin_hm_github__get_secret_scanning_alert,
  mcp__plugin_hm_github__get_tag,
  mcp__plugin_hm_github__get_team_members,
  mcp__plugin_hm_github__get_teams,
  mcp__plugin_hm_github__github_support_docs_search,
  mcp__plugin_hm_github__issue_artifact_read,
  mcp__plugin_hm_github__issue_dependency_read,
  mcp__plugin_hm_github__issue_read,
  mcp__plugin_hm_github__issue_write,
  mcp__plugin_hm_github__list_automation_revisions,
  mcp__plugin_hm_github__list_automations,
  mcp__plugin_hm_github__list_available_automation_tools,
  mcp__plugin_hm_github__list_available_automation_triggers,
  mcp__plugin_hm_github__list_branches,
  mcp__plugin_hm_github__list_code_scanning_alerts,
  mcp__plugin_hm_github__list_commits,
  mcp__plugin_hm_github__list_copilot_spaces,
  mcp__plugin_hm_github__list_dependabot_alerts,
  mcp__plugin_hm_github__list_discussion_categories,
  mcp__plugin_hm_github__list_discussions,
  mcp__plugin_hm_github__list_gists,
  mcp__plugin_hm_github__list_global_security_advisories,
  mcp__plugin_hm_github__list_issue_fields,
  mcp__plugin_hm_github__list_issue_types,
  mcp__plugin_hm_github__list_issues,
  mcp__plugin_hm_github__list_label,
  mcp__plugin_hm_github__list_notifications,
  mcp__plugin_hm_github__list_org_repository_security_advisories,
  mcp__plugin_hm_github__list_pull_requests,
  mcp__plugin_hm_github__list_releases,
  mcp__plugin_hm_github__list_repository_collaborators,
  mcp__plugin_hm_github__list_repository_security_advisories,
  mcp__plugin_hm_github__list_secret_scanning_alerts,
  mcp__plugin_hm_github__list_starred_repositories,
  mcp__plugin_hm_github__list_tags,
  mcp__plugin_hm_github__projects_get,
  mcp__plugin_hm_github__projects_list,
  mcp__plugin_hm_github__pull_request_artifact_read,
  mcp__plugin_hm_github__pull_request_read,
  mcp__plugin_hm_github__repository_ruleset_read,
  mcp__plugin_hm_github__search_code,
  mcp__plugin_hm_github__search_commits,
  mcp__plugin_hm_github__search_issues,
  mcp__plugin_hm_github__search_orgs,
  mcp__plugin_hm_github__search_pull_requests,
  mcp__plugin_hm_github__search_repositories,
  mcp__plugin_hm_github__search_users,
  mcp__plugin_hm_github__ui_get
effort: low
---

GitHubのpull requestを新しく作成します。
タイトルと本文を生成し、
`manual`確認モードではユーザの確認を取ってから作成し、
`auto`確認モードでは確認を取らずにそのまま作成します。
既存のPRの更新は扱いません。

# 同期とpush

最初に、`Bash`ツールで補助コマンドの`sync-and-push`を1回だけ実行してください。
baseブランチをfetchし、
必要なら現在のブランチをその上にrebaseして、
`origin`へpushします。

このスキルに渡された引数は`$ARGUMENTS`です。
引数を空白で分割したトークンを、
それぞれ単一引用符で囲んだ別々の引数として、そのまま順番に渡します。
トークンに単一引用符が含まれる場合は、その単一引用符を`'\''`に置き換えます。
引数が空の場合は引数なしで実行します。
確認モードの指定も含めて全てのトークンを渡し、
どれが確認モードでどれがbaseブランチかは`sync-and-push`に判断させます。

```bash
sync-and-push 'manual' 'release-26.05'
```

baseブランチの名前には、gitが許す`;`や`$()`や`|`などのシェルのメタ文字が含まれることがあります。
引用符で囲まずに渡すと、
ブランチ名の一部が別のコマンドとしてシェルに解釈されてしまいます。
引数をスキルの読み込み時のコマンドに埋め込まずにこの手順で実行しているのも、
埋め込むと引用符で囲まれないままシェルに渡されるためです。

`sync-and-push`は副作用のあるコマンドなので、
失敗した場合も含めて、このスキルの中で実行し直しません。

成功していれば、以下の8つのキーが`key=value`の形で1行ずつ出力されています。

- `current`: 現在のブランチです。
- `head`: PRの作成で`head`に渡す値です。
  `origin`のownerがPR先のリポジトリのownerと異なる場合、
  つまりforkからのPRの場合は`<originのowner>:<current>`の形になり、
  それ以外の場合は`current`と同じです。
- `base`: baseブランチです。
  引数で指定されていなければ、PR先のリポジトリのデフォルトブランチです。
- `owner`と`repo`: PR先のリポジトリです。
- `rebased`: 現在のブランチをbaseブランチの上にrebaseしたかを、`true`か`false`で表します。
- `action`: 行ったpushの種類です。
  `none`はpushが不要だったこと、
  `initial`は初回のpush、
  `normal`は通常のpush、
  `force`は`--force-with-lease`による上書きを表します。
- `commits`: PRに含まれるコミットの数です。

## 失敗していた場合

8つのキーが揃っていない場合は、`sync-and-push`が失敗しています。
エラーメッセージが出力されていればそのままユーザに報告し、
PRを作成せずに終了してください。
キーの値を推測で補って続行したり、
自分で`git rebase`や`git push`を実行してやり直したりはしません。
`sync-and-push`は安全に進められない状態を検出して止まっているので、
自分で続行すると既存のPRのブランチを上書きする恐れがあるためです。

以下のエラーは、補足を添えて報告します。

- `Failed to rebase`で始まるエラー: rebaseがコンフリクトなどで失敗しました。
  `git rebase --abort`で巻き戻し済みなので、ブランチはrebaseの前の状態です。
- `Command failed: git rebase --abort`で始まるエラー:
  未コミットの変更が残っているなどの理由で、rebaseを開始できませんでした。
- `An open pull request`で始まるエラー:
  force pushが必要な状態で、現在のブランチをheadとするopen PRが既にありました。
  force pushは行われていません。
  このスキルは新規作成だけを扱うので、既存のPRを更新するようユーザに促してください。
  baseブランチが進んでいた場合は、ローカルのブランチがrebaseされた状態のまま残っているので、
  そのことも伝えます。

# 確認モード

このスキルに渡された引数は`$ARGUMENTS`です。
引数には確認モードとbaseブランチが順不同で並び、どちらも省略できます。

引数を空白で分割したトークンのうち、
`manual`または`auto`と完全に一致するものだけが確認モードの指定です。
それ以外のトークンはbaseブランチの指定で、
`sync-and-push`が処理済みなので解釈する必要はありません。
部分一致では判定しません。
`auto-update`のようなbaseブランチ名を`auto`と取り違えると、確認が省略されてしまうためです。

- `manual`が指定されている場合は、`commits`の値に関係なく`manual`です。
  `auto`も同時に指定されている場合も`manual`として扱い、
  そう判断したことを完了報告で伝えます。
- `auto`だけが指定されている場合は`auto`です。
- どちらも指定されていない場合は、`commits`が`1`で、
  リポジトリにpull requestテンプレートが無ければ`auto`、それ以外なら`manual`です。
  コミットが1つだけでテンプレートが無いPRは、
  そのコミットメッセージをそのままタイトルと本文に使うので、
  コミットのときに確認した内容を改めて確認する必要がないためです。
  テンプレートがあると、本文はテンプレートを埋めて書き直すので、確認が要ります。
  テンプレートの有無は、PR内容の準備で`pr-style`を読み込むまで分からないので、
  `commits`が`1`の場合の確認モードは、読み込んだ後に確定します。

# PR内容の準備

`Skill`ツールで`pr:pr-style`スキルを呼び出し、
そのガイドラインに従って、
コミット履歴とdiffの把握、タイトルと本文の生成、アサインとラベルの決定を済ませてください。
リポジトリ固有のCONTRIBUTINGとpull requestテンプレートは`pr-style`が読み込むので、
このスキルで改めて読み込む必要はありません。

baseブランチは、
PR先のリポジトリ(`owner`/`repo`)を指すremoteのremote追跡ブランチへfetchされていて、
ローカルのbaseブランチは更新されていません。
コミット履歴とdiffは、このremote追跡ブランチ`<remote>/<base>`と比較してください。
`<remote>`は、`head`が`current`と同じ場合は通常`origin`です。
異なる場合はforkからのPRなので、
`git remote -v`でURLが`owner`/`repo`を指すremoteの名前を確かめます。

確認モードの指定が無く、`commits`が`1`の場合は、ここで確認モードを確定します。
`pr-style`にpull requestテンプレートが埋め込まれていれば`manual`、無ければ`auto`です。
以降の節の「`manual`確認モードの場合」と「`auto`確認モードの場合」は、ここで確定した確認モードで判断します。

# 一時ファイルへの書き出し

以下は、このスキルが読み込まれた時点で`prepare-editmsg`が出力した、
`PULLREQ_EDITMSG`ファイルの絶対パスです。
セッション固有の一時ディレクトリだけが作成済みで、ファイルはまだありません。

!`prepare-editmsg`

このパスに`Write`ツールで、
1行目をタイトル、空行を挟んで本文、という構造で書き出してください。

# タイトルと本文の検査

書き出したら、`commit`プラグインが提供する以下のコマンドで検査してください。

```bash
run-commit-msg-hook <PULLREQ_EDITMSGのパス>
```

`git commit`が起動するのと同じ`commit-msg`フックで、
`PULLREQ_EDITMSG`をコミットメッセージとして検査します。
フックが設定されていない場合は、何も検査せずに成功します。

コマンドが失敗した場合は、
出力された指摘に従ってタイトルと本文を修正し、再実行してください。
3回修正しても検査を通らない場合は、
修正を続けず、指摘の内容をユーザに報告して指示を仰ぎます。
`auto`確認モードでも、直すべき指摘が残っている内容ではPRを作成しません。

フックはファイルを書き換えることがあるので、
検査を終えたら`Read`ツールでファイルを読み直し、
以降はその内容をタイトルと本文として使ってください。

## リポジトリに固有のスタイルとぶつかる指摘

リポジトリに固有のスタイルの通りに書いた部分への指摘は直しません。
フックが検査するのはデフォルトのスタイルで、
食い違う部分ではリポジトリに固有のスタイルを優先するためです。
`commit-style`の優先順位で、プロジェクトのスタイルとぶつかるフックの指摘を無視するのと同じ扱いです。

リポジトリに固有のスタイルであることが、以下からはっきり読み取れる部分に限ります。

- リポジトリのpull requestテンプレート
- リポジトリの`CONTRIBUTING.md`
- 過去のmerged PR
- `commit-style`が読み込む、プロジェクト固有の指示と既存のコミット

残った指摘がそのような部分へのものだけになったら、検査を終えて先へ進みます。
無視した指摘は、`manual`確認モードでは確認の質問文に、
`auto`確認モードでは内容の提示に添えて、完了報告でも伝えます。

# ユーザによる確認

`manual`確認モードの場合だけ行います。

タイトルと本文の全文をコマンドの出力で見せてから、
`AskUserQuestion`ツールで、この内容でPRを作成してよいかを確認してください。

## 全文の表示

`commit`プラグインが提供する以下のコマンドで、タイトルと本文の全文をユーザに見せます。

```bash
show-editmsg <PULLREQ_EDITMSGのパス>
```

全文はこのコマンドの出力だけで見せます。
自分の文章として出力し直しません。
ツールの実行の前に書いた文章は、ユーザの画面に表示されないことがあるためです。
質問文にも全文は含めません。
次の節の通り、質問文は長くできないためです。

## 質問文

質問文は、空行を含めて12行以内に収めます。
Claudeモバイルアプリは、13行以上ある質問文の改行を全て空白に置き換えて、
1段落として表示するためです。
コードフェンスなどのMarkdownの記法も使いません。
質問文ではMarkdownがほとんど描画されず、行数も増えるためです。

質問文には以下を含めます。

- この内容でPRを作成してよいかを尋ねる文。
  全文が直前のコマンドの出力にあることも伝えます。
- タイトル。
  そのまま含めます。
- 本文。
  3行以内ならそのまま含めます。
  3行を超えるなら3行以内に要約して、要約であることを示します。
- アサインするユーザと付与するラベル。
  1行にまとめます。
- 検査で無視した指摘がある場合は、その指摘。
  1行にまとめます。

タイトルと本文の要約を含めるのは、
モバイルアプリでは、質問の表示中にすぐ読めるのが質問文だけであるためです。
アサインするユーザと付与するラベルを含めるのは、
`PULLREQ_EDITMSG`に書かれておらず、コマンドの出力には現れないためです。

## 選択肢

選択肢は以下の2つです。

- このまま作成する(Recommended): 生成した内容で作成します。
- テキストエディタで編集する: エディタで編集してから作成します。

「このまま作成する」が選ばれた場合は、`PULLREQ_EDITMSG`の内容のままPRの作成へ進みます。

`Other`の自由入力で修正を指示された場合は、
指示に従って内容を修正し、もう一度確認を取ります。
タイトルと本文の修正は`PULLREQ_EDITMSG`に反映します。
確認は全文の表示からやり直して、修正した後のタイトルと本文を見せます。

質問がキャンセルされた場合は、PRの作成をやめるという意思表示として扱い、
PRを作成せずに終了します。

## テキストエディタで編集する場合

以下のコマンドを実行して、ユーザに編集してもらいます。
編集の途中で打ち切られないように、タイムアウトは最大の600秒にします。

```bash
konoka-pr-editor <PULLREQ_EDITMSGのパス>
```

コマンドが正常に終了したら、
`Read`ツールでファイルを読み直し、その内容でPRの作成へ進みます。
コマンドが異常終了した場合は、PRの作成をやめるという意思表示として扱い、
PRを作成せずに終了します。

# 内容の提示

`auto`確認モードの場合だけ行います。

`commit`プラグインが提供する以下のコマンドで、タイトルと本文の全文を表示してください。

```bash
show-editmsg <PULLREQ_EDITMSGのパス>
```

`manual`確認モードと同じく、全文はこのコマンドの出力だけで見せて、自分の文章として出力し直しません。
続けて、アサインするユーザと付与するラベルを、テキストメッセージとして出力してください。
確認を取らない場合も、`manual`確認モードと同じく作成の直前に内容が目に入るようにするためです。

`AskUserQuestion`ツールは呼ばず、ユーザの応答を待たずにPRの作成へ進みます。

# PRの作成

GitHub MCPの`create_pull_request`でPRを作成してください。

- `owner`、`repo`、`head`、`base`: `sync-and-push`の出力の同じ名前のキーの値です。
  forkからのPRでは`head`が`current`と異なるので、`head`を`current`で代用しません。
- `title`: `PULLREQ_EDITMSG`の1行目です。
- `body`: `PULLREQ_EDITMSG`の空行より後の本文です。
- `maintainer_can_modify`: `true`にします。
  forkからのPRでも、maintainerがブランチを直接修正できるようにするためです。
- `draft`: ユーザが明示的に指示した場合だけ`true`にし、それ以外は省略します。

organizationが所有するforkからのPRなど、
`maintainer_can_modify`が原因で作成に失敗した場合は、
`maintainer_can_modify`を省略して作成し直してください。

返ってきたPRの番号とURLを、以降で使います。

# アサインとラベルの設定

PRを作成するAPIはアサインとラベルを同時に設定できないので、
作成の直後にGitHub MCPの`issue_write`で設定します。
アサインとラベルが付いていない時間を短くするために、
PRの作成との間に他の処理を挟まず、1回の呼び出しで両方を設定してください。
アサインとラベルは、PR内容の準備で決めたものを使います。

- `method`: `"update"`
- `owner`、`repo`: `sync-and-push`の出力の同じ名前のキーの値です。
- `issue_number`: 作成したPRの番号です。
- `assignees`: アサインするユーザのloginの配列です。
- `labels`: 付与するラベルの配列です。付与するラベルが無ければ省略します。

他人のリポジトリへのPRなどでは、権限が足りずにこの設定が失敗することがあります。
その場合もPRは作成済みなので、作成し直さず、
PRは作成できたがアサインやラベルを設定できなかったことを報告してください。

# 完了報告

PRのURL、アサインしたユーザ、付与したラベルを報告してください。
タイトルと本文は作成の前に提示済みなので、全文を繰り返す必要はありません。
