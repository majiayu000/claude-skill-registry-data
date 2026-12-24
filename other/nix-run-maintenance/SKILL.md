---
name: nix-run-maintenance
description: Package recurring multi-step maintenance, such as regenerating lockfiles or hashes for dependencies, as a single `nix run .#<name>` script in the flake instead of a written procedure. The script stops after generating and formatting files and never commits. Use when proposing a multi-step maintenance procedure or adding a maintenance script to a Nix flake.
user-invocable: false
---

# 定型のメンテナンスは`nix run`の1回で済ませる

繰り返し行う定型のメンテナンスは、手順書ではなく、
1回の`nix run`で完結するスクリプトにしてください。
複数のコマンドを順に実行する手順を提案しそうになったら、それをスクリプトにします。
手順書だと、実行の漏れや手順の間違いが起きるためです。

依存のロックファイルやhashの再生成のように、
複数のコマンドとファイルの書き換えを組み合わせる作業が対象です。
既に1つのコマンドで済むものは、そのままそのコマンドを使います。
例えば`flake.lock`の更新は`nix flake update`で済むので、スクリプトにはしません。

## スクリプトの作り方

flakeの`packages`に`writeShellApplication`で載せて、
`nix run .#<name>`で実行できるようにします。
`writeShellApplication`については[nix-tasuke:writer-function](../writer-function/SKILL.md)を参照してください。

```nix
# コミットはしない: 生成物の差分を確かめてから、人がコミットの単位を決めるため。
update-deps = pkgs.writeShellApplication {
  name = "update-deps";
  runtimeInputs = [ pkgs.git ];
  text = ''
    cd "$(git rev-parse --show-toplevel)"
    "$(nix build --no-link --print-out-paths .#my-package.fetch-deps)" deps.json
    nix fmt deps.json
  '';
};
```

- スクリプトの先頭でリポジトリのルートへ移動して、どこから実行しても同じように動くようにします。
  `self`や`./.`はストアにコピーされた読み取り専用のソースを指すので、
  書き換える対象には使いません。
- 使うコマンドは`runtimeInputs`に並べて、実行時の依存を明示します。
  `nix`は`nix run`で起動した環境のものを使うので並べません。
- ネットワークを使う処理も、固定出力のderivationにできるなら、
  サンドボックスの中で実行するderivationにします。
  出力のハッシュを前もって決められない処理や、作業ツリーを書き換える処理は、
  サンドボックスの中では実行できないので、`nix run`で起動するスクリプトにします。
- スクリプトの中で呼ぶ`nix build`などは、その時点の作業ツリーでflakeを評価し直します。
  前の段階で書き換えたファイルを後の段階に反映させたい時は、この順で呼びます。
  flakeはGitが追跡していないファイルを評価しないので、
  スクリプトが新しく作ったファイルを後の段階で使う時は、
  `git add --intent-to-add`で追跡させてから呼びます。

## 生成と整形までで終わる

スクリプトは、ファイルの生成と整形までを行って終わります。

- 生成したファイルは、最後に`nix fmt <files>`でリポジトリのフォーマットに揃えます。
- コミットはしません。
  生成物の差分を確かめてから、他の変更とまとめる単位を人が決めてコミットするためです。

コミットしない理由は、スクリプトの定義のそばにコメントで残します。
