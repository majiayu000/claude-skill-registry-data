---
name: personal-site-launch
description: 新しい個人用のサイト(private な静的サイト)または Web アプリ(Worker + D1 + Cloudflare Access)を、初回の配信まで 1 回の起動で進める手順。サイトを新設・新しいアプリを作る・Worker を足す・サイトを Cloudflare に載せる・個人用アプリの初回配信・サイトの雛形・deploy job の雛形・サイト一覧に足す・許可リストに足す、といった依頼で使う。add a new personal site, launch a private Worker, first deploy of a personal web app、といった英語の文脈でも使う。非公開のインフラのリポジトリ 2 つに 1 行ずつ足す PR を作り、人が `bootstrap/` を適用するのを 1 手順ずつ案内し、サイトのリポジトリに雛形を置いて配信を確かめる。標準は docs/agents/personal-web-app.md と docs/agents/deploy-worker.md、設計は docs/agents/personal-site-launch.md。
---

新しい個人用サイトを、**初回の配信まで**、エージェントが一貫して進める。本人の操作は、plan の確認、`bootstrap/` の適用、ブラウザでのログインと画面の確認、Website 欄の 1 行だけにとどめる。設計と根拠は `docs/agents/personal-site-launch.md`、標準は `docs/agents/personal-web-app.md`(入力と保存を持つアプリ)と `docs/agents/deploy-worker.md`(静的サイト)。

この skill は公開リポジトリにある。**非公開リポジトリの名前や所有者を、ここにも、雛形にも、PR 本文にも書かない**
(ADR-0034。dotfiles の PR 本文に書くと、bleep の検査で止まる)。2 つのインフラリポジトリは、§1 のコマンドで場所を引く。

## 0. 入力と、前提の確認

入力は 3 つ。本人に聞く前に、分かるものは読み取る。

| 入力 | 既定 | 備考 |
|---|---|---|
| サイトのリポジトリ(`OWNER/REPO`) | cwd の origin | GitHub に無ければ、先に `repo-charter` で作る(この skill は作らない) |
| Worker 名 | リポジトリ名 | workers.dev の URL に出る名前。Access の宣言が、この名前で Worker を引く |
| 種類 | 聞く | `static`(閲覧だけ)または `app`(画面から入力し、D1 に保存する。本人だけが使う) |

選び方は `deploy-worker.md`「どちらに置くか」 と `personal-web-app.md`「どれを選ぶか」。誰でも閲覧してよいサイトは、この skill の対象外とする
(`GitHub Pages`。`repo-governance` の `astro-site`)。

サイトのリポジトリが、`repo-governance` の種まき(`.github/zizmor.yml`・`renovate.json`・`ci.yml` の `ci-passed`)を受けていることを
確かめる。受けていなければ、先に `repo-governance` で播く。`uses: tarotene/dotfiles/...@main` は、`zizmor.yml` が無いと
`unpinned-uses` で落ちる(この skill の雛形は、`zizmor.yml`・`renovate.json` を持たない。正本は `repo-governance` の 1 か所)。

## 1. 場所を引く

2 つのインフラリポジトリ(Cloudflare を宣言するもの、Google Cloud を宣言するもの)の場所を、**単体の呼び出し**で 1 つずつ引く。

```
cloudflare-hub
gcp-hub
```

出力された絶対パスを読み、以降のコマンドに**リテラルで**書く。`$(cloudflare-hub)` を `herdr`・`git`・`gh` のコマンドに埋め込まない
(除外コマンドは、コマンド置換を含むと sandbox 内に残り、認証に失敗する)。未設定で終了コード 1 になった場合は中断し、本人にマーカーの配置方法を案内する(1 手順ずつ、§6 の型。`docs/operations.md` のマーカーの表が正本)。

## 2. 数値のリポジトリ ID

```
gh api repos/OWNER/REPO --jq .id
```

許可リストは、名前ではなく数値 ID で保持する(許可リストの宣言のコメントに「ids, not names」とある)。

## 3. Google Cloud を宣言するリポジトリに、1 行(PR)

`herdr worktree create --cwd <§1 の絶対パス> --branch feat/site-<Worker 名>` で worktree を作成する(単体で実行する)。
作成した worktree で、まず `git fetch origin`(単体)を実行し、`origin/main` との差分を `git log` で確認して、差分があれば `git rebase origin/main` を実行する。

`bootstrap/cloudflare.tf` の `local.site_repository_ids` に 1 行追加する。静的サイトは `static`、D1 を持つアプリは `d1` 側に追加する:

```
    static = {
      "<リポジトリ名>" = "<数値 ID>"
    }
```

1 つのサイトを `static` と `d1` の両方に記述しない。追加した行が、そのまま WIF の信頼関係になる(D1 用の `d1` は main からのみ読み取れる)。
PR のタイトルは `feat(bootstrap): let <リポジトリ名> read the shared Cloudflare deploy token` とする。本文は `pr-description` スキルに従う。

## 4. アプリのとき: Cloudflare を宣言するリポジトリに、1 行(PR)

種類が `app` の場合(D1 を持つ、または JWT をサイトで検証する)のみ実施する。§3 と同じ手順で worktree を作成し、`bootstrap/sites.tf` の
`site_repos` に 1 行追加する:

```
    "<Worker 名>" = { repo = "<リポジトリ名>", d1 = true, app = true }
```

`resource` ブロックは増えないため、そのリポジトリの `docs/assets/architecture.d2` は変更しない。`static` の場合は、このリポジトリには何も追加しない。

## 5. 人が `bootstrap/` を適用する

**順序**: §3 の PR をマージ → Google Cloud を宣言するリポジトリで `bootstrap/` を適用 →(`app` の場合)§4 の PR をマージ →
Cloudflare を宣言するリポジトリで `bootstrap/` を適用。適用手順の正本は、各リポジトリの README の Usage と
「Applying `bootstrap/`」 とする(複製せず参照し、§6 の形式で 1 手順ずつ案内する)。

中断する条件を適用の前に本人へ伝える: plan に `replace`・`destroy` の行があれば、`apply` を実行しない。plan はファイルに出力させ
(`tofu plan -no-color > plan.txt`)、エージェントが全文を確認してから承認を出す。既知の注意点:

- `tofu init` が KMS の `PermissionDenied`: 通常の gcloud の既定プロジェクトが、状態の鍵のプロジェクトと異なる。
  `GOOGLE_APPLICATION_CREDENTIALS` で、別の gcloud 設定で作成した認証情報ファイルを直接指定する(`tofu` は `CLOUDSDK_CONFIG` を読み取らない)。
- `tofu init` が `.terraform.lock.hcl` を書き換える。適用後、`git checkout --` で戻す。
- Cloudflare を宣言するリポジトリの適用に使う一回限りのユーザートークンは、期限を翌日にし、D1 は **Edit** まで最初から付与して、適用後にダッシュボードで削除する(Read だけだと、D1 の更新が `401` で拒否される)。

## 6. 人手の作業の進め方(同期的に、1 手順ずつ)

本人の端末・ブラウザでの作業は、手順の一覧を渡すだけで終わらせず、次の型で進める(共有 AGENTS.md「人手の作業が残ったら…」、
tarotene/dotfiles#1662 の型)。

1. **場所の地図を、最初に 1 回出す**: ブラウザ、新しい端末ウィンドウ、このセッションのどれで何をするかを示す。
2. **1 回に 1 手順**(同じ場所での連続した 2〜3 手順まで)。次の手順は、本人の 「できた」 を受けてから提示する。
3. **コマンドは、返答内に 1 つのコードブロック**で出す(`/copy` で選ぶ際、ブロックが複数あると選択画面になる)。zsh で動く形にする。
4. **本人の端末の出力は、ファイルに書き出させる**。永続する場所(`~/.local/state/claude/` の下など)に書き出させ、エージェントがその絶対パスを読み取る。セッション限りの一時パスは、本人の手順に含めない。クリップボードには頼らない。
5. **機密値は、会話にもファイルにも出力しない**。値の入力は、エコーを無効にした `read` で端末内だけで完結させる。
6. **手順ごとに、目的・場所・入力値・完了の確認・根拠**を書く。画面の名称で確かめていないものは「未確認」と書く。
7. **止まる条件を、手順の前に書く**(何が出たら `apply` せずに止まるか)。
8. **失敗の出力は、読んでから原因を言う**。推測と事実を分ける。
9. **環境を汚さない直し方を選ぶ**(設定の置き場を、その窓だけ環境変数で変える、など)。

## 7. サイトのリポジトリに、雛形を置く(PR)

`herdr worktree create --cwd <サイトのリポジトリ> --branch feat/deploy-<Worker 名>`。`~/.claude/skills/personal-site-launch/templates/`
(この skill のディレクトリ)から、種類に合う雛形を複写する。

| 複写元 | 複写先(サイトのリポジトリ) |
|---|---|
| `common/mise.toml` | `mise.toml` |
| `<種類>/wrangler.jsonc` | `wrangler.jsonc` |
| `<種類>/package.json` | `package.json` |
| `<種類>/.gitignore` | `.gitignore`(既存があれば、足りない行だけ足す) |
| `<種類>/.github/workflows/ci.yml` | `.github/workflows/ci.yml`(種まきの最小形を置き換える。`ci-passed` を残す) |
| `<種類>/README.section.md` | `README.md` に節として足す |
| `<種類>/AGENTS.section.md` | `AGENTS.md` に節として足す(なければ作る) |

雛形の `__X__` を置換する。取りこぼしは、複写したあとの検査で見つける:

| 印 | 値 |
|---|---|
| `__WORKER__` | Worker 名 |
| `__COMPAT_DATE__` | **UTC の**今日(`date -u +%F`)。JST の日付は、UTC では未来日になり、`wrangler` が拒否する |
| `__NODE_MAJOR__` | Node の主版(例: `24`)。`package.json` の `engines` を満たす |
| `__DESCRIPTION__` | サイトの 1 行の説明 |
| `__BUILD_COMMAND__` | static: `./dist` に成果物を出すコマンド。app: `npm run build` の中身 |
| `__BACKUP_TIER__` | app だけ。`再入力できる。D1 の Time Travel(無料枠で 7 日)だけに頼る。` か、`戻せない記録を含む。…`(`personal-web-app.md`「バックアップ」の 2 段。本人に聞く。既定は前者) |

```
grep -rn '__[A-Z0-9_]*__' . --exclude-dir=node_modules --exclude-dir=.git
```

出力が**空**になるまで完成とみなさない。そのあと、`wrangler` を完全に pin する(版の正本は `package.json` の完全一致):

```
npm install --save-exact --save-dev wrangler
```

`app` は、さらに `jose`(`dependencies`)、`@cloudflare/workers-types`・`typescript`・`@types/node`(`devDependencies`)を同じ形で入れる。
`jose` は、採用前に保守表示と最終 commit を確認する(`personal-web-app.md`「未確認」)。アプリの Worker 本体(JWT の検証、経路の表、migrations)は、
雛形に含めない。`personal-web-app.md` の「認証」「経路と書き込み」「データ」に従って書く。

雛形の `uses:` の SHA は、複写した時点のものである。古ければ、サイトの Renovate が更新する(上げてから複写しなくてよい)。

PR を作成する。本文の `## 検証` に、`grep` が空だったこと、`npm ci --ignore-scripts` が通ったこと、ローカルの `wrangler` の dry-run(`npx --no-install wrangler deploy --dry-run`)の結果を書く。

## 8. 配信の確認

PR をマージしたあと(マージは本人。§3・§4 の適用が済んでいること)、`Deploy` job のログを確認する:

- WIF のサインインの step が通り、`Uploaded` と `Deployed` が出ている。`app` は、`d1 migrations apply` が成功している。
- `access-login-check` が通っている(ログインなしのリクエストが、Access のログインへ 302 で転送される)。
- 新しい Worker の最初のデプロイで `10007` が出ても、action が `wrangler triggers deploy` を最大 6 回再試行する。再試行が尽きて失敗した場合は、
  手動で `wrangler triggers deploy` を実行する前に、ダッシュボードの Workers 一覧で Worker が作成されているかを確認する。

そのあと、本人に依頼する(§6 の型。1 手順ずつ): ブラウザで https://`<Worker 名>`.`<アカウントのサブドメイン>`.workers.dev/ を開き、GitHub でログインして画面が表示されることを確認する。
`app` は、画面から 1 件保存して、読み戻せることも確認する。

JWT の改ざん(`POLICY_AUD` を誤る)で 401 になることは、本番環境に影響を与えるため、デプロイ時には確認しない。アプリの単体試験(JWT の異常系)で確認する。

## 9. Website 欄と、配信確認の記録

リポジトリの About の Website 欄は管理者権限が必要で、CI からは設定できない(`GITHUB_TOKEN` は `administration` の権限を持てず、App にその権限を付与するとブランチ保護やリポジトリの削除にも及ぶ)。手動で実行する 1 行を、§6 の形式で渡す(`!` 付き):

```
gh repo edit OWNER/REPO --homepage https://<Worker 名>.<アカウントのサブドメイン>.workers.dev/
```

`-R` は付けない(`gh repo edit` はリポジトリを引数に取る)。実行後に `gh repo view OWNER/REPO --json homepageUrl --jq .homepageUrl` で読み戻す。

配信確認の記録は、読み戻した結果だけを、サイトの雛形の PR に 1 つのコメントとして残す: 配信 run の URL、Uploaded/Deployed、
`access-login-check`、(app は)マイグレーション、本人がログインして画面を確認したこと、Website 欄の読み戻し。確かめていない項目は「未確認」と書く。

## 既知の摩擦(手順で避ける)

- 別のリポジトリの worktree で `git` を呼ぶとき、cwd が元に戻るため `cd <worktree> && git …` と並べる必要がある。
  その呼び出しには `SANDBOX_COMPOUND_GUARD_ALLOW=1` を付け、承認を得て `dangerouslyDisableSandbox` で実行する。
  読み取りのみなら `git -C <worktree>` でよい。`git -C` で `commit` しない(署名が `No secret key` で失敗する)。
- `gh issue create --assignee` が非公開リポジトリ名の検査に当たることがある。自分なら `@me` と書く。
- `git push -u` が `.git/config` のロックにより upstream を書き込めないことがある。push は成功しているため、`git branch --set-upstream-to` は別の呼び出しに分ける。
- 編集は、worktree の絶対パスを指定した Edit/Write で行う(`sed -i` などは sandbox の書き込み許可外となるため失敗する)。
- 新しいファイルは、`nix build`・`nix flake check` の前に `git add -N <path>` を実行する(flake は git が追跡するファイルのみを参照する)。

## 未実測

- この skill の初回の実走(次に新しいサイトを追加するとき)。
- 新しい Worker で、`database_id` なしの設定から `wrangler deploy` が D1 の束縛を名前で作成する経路(既存の Worker の束縛は引き継がれた)。
- 初回配信の `10007` の再試行が、実際の新しい Worker で成功する間隔。
