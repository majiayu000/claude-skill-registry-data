---
name: install
description: Install the renga binary. Use when the user wants to install or reinstall renga, either from crates.io or from a local build.
---

# install skill

`renga` をインストールする。インストール方法を選択できる。

## インストール方法の選択

以下の2つの方法があります。どちらを使うかをユーザーに確認してから実行する。

**A. crates.io からインストール（通常推奨）**
- 公開済みの安定版をインストールする場合に使う
- コマンド: `cargo install renga`

**B. ローカルビルドからインストール（開発中の動作確認用）**
- 現在のソースコードをビルドしてインストールする場合に使う
- コマンド: `cargo install --path .`（A と同じ `~/.cargo/bin` を置き換える）

## Steps（A: crates.io からインストール）

1. ユーザーに「crates.io からインストール」を確認する
2. `cargo install renga` を実行する
3. `renga --version` で確認する

## Steps（B: ローカルビルドからインストール）

1. ユーザーに「ローカルビルドからインストール」を確認する
2. `cargo install --path .` を実行する
3. `renga --version` で確認する

## Rules

- どちらの方法を使うかをユーザーに確認してから実行する
- ビルド・インストールが失敗したらエラーを報告する
- インストール後に `renga --version` の出力をユーザーに示す
