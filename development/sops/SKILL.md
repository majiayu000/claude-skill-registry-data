---
name: sops
description: Guidelines for handling secrets encrypted with sops. Never let decrypted plaintext reach the conversation; let sops decrypt and pass secrets to other processes via `exec-env` or `exec-file` instead, and leave editing to the user. When `.envrc` loads secrets, keep the load going even if decryption fails, so that work needing no secrets still runs without the key. Use when a repository contains `.sops.yaml`, a `secrets/` directory, sops-encrypted YAML/JSON/dotenv files, or an `.envrc` that loads secrets via sops.
user-invocable: false
---

# sopsで暗号化されたシークレットの取り扱い

復号した平文を会話に出さないでください。
会話のログはローカルの履歴ファイルやサービス側のサーバに残るので、
一度出力した平文は、後から暗号化し直しても漏れたままになります。

問題になるのは復号という操作そのものではなく、
平文がツールの結果やファイルの読み取りを通じて会話に入ることです。
sopsに復号させて、その結果を自分では見ずに別のプロセスへ直接渡すのは問題ありません。

自動モードのガードが`sops -d`などをブロックするのは正しい動作です。
ブロックされたら、同じ出力を別の手段で得ようとせず、平文を見ずに済む形へ組み替えてください。
組み替えても平文を見ないと目的を達成できないときにだけ、その作業をユーザに任せます。

## 禁止する操作

復号した結果が、標準出力やファイルやツールの結果として会話に入る操作は全て禁止です。
以下は代表例で、形を変えても同じです。

- `sops -d`、`sops --decrypt`、`sops decrypt`の出力をそのまま受け取る。
- `sops -d --extract '["key"]'`で一部だけを取り出す。
- `sops -d ... | grep`や`sops -d ... | jq`のように、パイプで一部だけを出す。
- `sops exec-env file 'env'`、`sops exec-env file 'printenv'`、`sops exec-file file 'cat {}'`のように、
  渡した先のコマンドで平文を出力する。
- 復号した結果を一時ファイルに書き出して`Read`する。
- PythonやNodeなど、別の言語やライブラリで復号する。
- direnvなどで既に環境変数に読み込まれている値を、
  `env`、`printenv`、`export -p`、`set`、`echo "$SECRET"`、`direnv export json`、`cat /proc/self/environ`で出力する。
  `env | grep`のような絞り込みも同じです。
- 平文の値を`.env`ファイルやソースコードやテストコードに書き込む。
- 平文のファイルをコミットする。

環境変数が設定されているかだけを知りたいときは、
`[ -n "${SECRET:-}" ] && echo set || echo unset`のように存在だけを確認します。

シークレットが正しいかを確かめたいときも、平文は出力しません。
長さやハッシュだけを出す工夫も不要です。
後述の`exec-env`でそのシークレットを実際に使うコマンドを実行し、
終了ステータスやエラーメッセージで判断してください。

## 平文を見ずにシークレットを使う

シークレットを必要とするコマンドは、sops公式ドキュメントの
[Passing Secrets to Other Processes](https://getsops.io/docs/usage/advanced/)
にある`exec-env`か`exec-file`を通して実行します。
復号はsopsが行い、平文は子プロセスにだけ渡されます。

- `sops exec-env file 'command'`: 復号した値を環境変数として子プロセスに渡します。
- `sops exec-file file 'command {}'`: 復号した内容をFIFO経由の一時ファイルとして渡します。
  `{}`がそのパスに置き換わります。

```console
sops exec-env secrets/env.yaml 'terraform plan'
sops exec-file secrets/kubeconfig.yaml 'kubectl --kubeconfig {} get pods'
```

渡した先のコマンドが、環境変数やファイルの中身を出力しないことを確認してください。
出力しないコマンドなら、ユーザに依頼せずに自分で実行して構いません。

`exec-env`に渡すファイルは、ネストのないフラットなキーと値だけで構成されている必要があります。
ネストしたマップやリストがあると、
`cannot use complex value in environment`のようなエラーで失敗します。

`sops -d file | command`のように復号結果をパイプで別のプロセスに渡す形も、
受け取る側が平文を出力しないなら原理的には同じです。
しかしガードは`sops -d`という文字列でブロックするので、`exec-file`で書くほうが確実です。

## 許可される操作

暗号化されたファイルそのものは読んで構いません。
sopsはキー名と構造を平文のまま残し、値だけを`ENC[AES256_GCM,...]`の形で暗号化するためです。
どのキーがあるか、どの鍵で暗号化されているかは、`Read`ツールや`yq`で確認できます。
ファイル末尾の`sops`セクションにあるメタデータ
(`pgp`、`age`、`kms`などの受信者の一覧、`lastmodified`、`mac`、`version`)も秘密ではありません。

平文を出力しないコマンドも使って構いません。

- `sops filestatus file`: ファイルが暗号化されているかを確認します。
- `sops updatekeys file`: `.sops.yaml`の鍵の変更をファイルに反映します。
- `sops rotate -i file`: データキーをローテーションします。
- `sops unset file '["key"]'`: キーを削除します。
- `sops -e -i file`: ユーザが用意した平文ファイルをその場で暗号化します。
  暗号化する前のファイルは`Read`しません。

`.sops.yaml`の`creation_rules`や`key_groups`は、通常の設定ファイルと同じように編集できます。
受信者の鍵を変えた後は`sops updatekeys`が必要です。

## 値の追加や変更

`sops file`や`sops edit file`は対話的にエディタを開くので、自分では実行できません。
値の追加や変更が必要なときは、ユーザにエディタでの編集を依頼してください。
Claude Codeでは、`! sops secrets/foo.yaml`のように`!`プレフィックスを付けると、
ユーザ自身がコマンドを実行できます。

ユーザが会話の中で既に値を示している場合に限り、
`sops set file '["key"]' '"value"'`で非対話的に書き込んで構いません。
値はJSONとして解釈されるので、文字列は二重引用符で囲みます。
ユーザが値を平文ファイルに用意した場合は、
`sops set --value-file path file '["key"]'`でそのファイルから読み込めます。
このときも平文ファイルは`Read`しません。

シークレットを新しく作る場合も、平文の内容を考えるのはユーザです。
自分が用意するのは、キー名の提案と、暗号化後のファイルを参照する設定の側だけです。

## .envrcからの読み込み

direnvでシークレットを環境変数に読み込むときは、
平文のファイルをディスクに置かず、sopsから直接読み込みます。
direnv公式wikiの
[Sops](https://github.com/direnv/direnv/wiki/Sops)
に載っている形に、復号に失敗しても止めない意図のコメントを足した、以下の形に従ってください。

```bash
# .envrc
use_sops() {
  local path=${1:-$PWD/secrets.yaml}
  # 復号に失敗しても読み込みは止めません。
  # シークレットの環境変数が入らないだけで、シークレットを使わない作業は進められます。
  # 復号の結果を変数への代入で受ける形に変えると、`set -e`で読み込みの全体が止まります。
  eval "$(sops -d --output-type dotenv "$path" | direnv dotenv bash /dev/stdin)"
  watch_file "$path"
}

use sops secrets/env.yaml
```

- `export`文は`sed`などで自前で組み立てず、`direnv dotenv bash`に変換させます。
  値を正しくクォートした`export`文になるためです。
- 読み込むファイルは、`exec-env`と同じくフラットなキーと値だけで構成します。
  ネストがあると、`--output-type dotenv`が`cannot use complex value in dotenv file`で失敗します。
- `.env`形式のファイルを暗号化するときは、`--input-type dotenv --output-type dotenv`を明示します。
  sopsは`.env`以外のファイル名をdotenvとして認識しないためです。

`.envrc`自体の編集やレビューは問題ありません。
ただし復号はdirenvがシェルの起動時に行うものです。
`.envrc`の中の復号コマンドを自分で単独で実行すると、平文が会話に出ます。

### 読み込む順序

`.envrc`の中では、以下の順に読み込みます。

```bash
# .envrc
# リポジトリで共有する、秘密でない値です。
dotenv_if_exists .env.development
# 開発環境です。
use flake
use sops secrets/env.yaml
# 各自の手元にだけ置く、上書き用の値です。
dotenv_if_exists .env.local
```

`use sops`は、`use flake`のような開発環境の読み込みより後に置きます。
`sops`コマンドそのものを開発環境が用意している場合、
先に置くと`sops`がまだ`PATH`に無く、復号できないためです。

手元の上書き用のファイルは最後に置きます。
先に読み込んだ値を、各自が差し替えられるようにするためです。
このファイルは`.gitignore`に登録して、コミットされないようにします。
シークレットは書きません。
平文のシークレットをディスクに置かないという方針は、このファイルでも同じです。

### 復号できない環境でも読み込みを止めない

復号できる鍵が無い環境でも、`.envrc`の読み込みは止めないでください。
CIや、鍵を持たない人のcloneや、エージェントのサンドボックスには、鍵が無いことがあります。
そのような環境でも、ビルドやテストのようにシークレットを使わない作業は進められるようにするためです。

上の`use_sops`は、復号に失敗しても読み込みを止めません。
sopsのエラーが表示されて、シークレットの環境変数が入らないだけで、後続の行は実行されます。
`.envrc`の冒頭に`set -euo pipefail`や`strict_env`を書いていても同じです。
復号の失敗はコマンド置換の中に留まり、`eval`は空の文字列を評価して成功するためです。

止まらないのは、`eval "$(...)"`という書き方の結果です。
復号の失敗を、終了ステータスとして`.envrc`の側へ伝える形には書き換えないでください。
復号の結果を`exports=$(sops -d ...)`のような代入で受ける形や、
復号の終了ステータスを調べて、失敗なら`return`や`exit`で抜ける形が当たります。

このような形にすると、書き方の細部によって、以下のどちらかになります。

- 読み込みの全体が止まる。
  direnvは止まった`.envrc`の環境を何も読み込まないので、
  シークレットと関係のない環境変数や開発環境まで使えなくなります。
  `set -e`が効いている`.envrc`での、`local`の宣言と分けた代入や、0以外を返す`return`が当たります。
  `exit 1`は、`.envrc`を読み込んでいるシェルごと終了させるので、`set -e`が効いていなくても止まります。
- エラーにならないまま、後続の行が実行されずに終わる。
  `exit 0`や、終了ステータスが0になる引数の無い`exit`が当たります。
  それまでの環境は読み込まれますが、手元の上書きのように後に置いた読み込みが黙って抜けます。

`local exports=$(sops -d ...)`のように宣言と同時に代入する形や、0を返す`return`で抜ける形は、
後続の行が実行されます。
しかし宣言と代入を分ける、`return`が0以外を返すようになるといった小さな変更で止まる形に変わるので、
これらにも書き換えません。
引数の無い`return`は直前のコマンドの終了ステータスを返すので、
`if ! ...; then return; fi`の形では0を返し、`... || return`の形では0以外を返します。

止めないのが意図であることを、上の例のように`use_sops`にコメントで残してください。
コメントが無いと、エラーを無視している誤りに見えて、止まる形へ直されやすいためです。

`[ -f secrets/env.yaml ]`のように、ファイルがある時だけ読み込む判定は足しません。
暗号化したファイルはリポジトリにコミットするので、cloneした直後からどの環境にもあります。
実際に起きるのは、ファイルはあるが復号できる鍵が無い場合で、ファイルの有無の判定では区別できません。

direnvの読み込みでsopsの復号のエラーが表示されても、
シークレットを使わない作業はそのまま進めて構いません。
鍵を探したり、別の手段で復号しようとしたりはしません。

### シークレットを使うコマンドは理由を示して止まる

読み込みを止めない代わりに、
シークレットを使うコマンドの側が、環境変数が無い時に理由の分かる形で止まるようにします。
空の値のまま外部のサービスへ問い合わせると、認証の失敗として現れて、
環境変数が入っていないことが原因だと分かりにくくなるためです。

エラーメッセージには、足りない環境変数の名前と、確かめ方を含めます。
確かめ方は、direnvが`.envrc`を読み込んでいるか、sopsが復号できているかです。
値そのものや、値の長さやハッシュは出しません。

```bash
: "${EXAMPLE_API_TOKEN:?EXAMPLE_API_TOKENが設定されていません。direnvが.envrcを読み込み、sopsが復号できているかを確かめてください}"
```

## Nix向けの統合

sops-nixなどのNix向けの統合では、
各Nixモジュールの`sops.secrets.*`の宣言を編集する範囲で作業します。
平文を出力しない点は同じです。
