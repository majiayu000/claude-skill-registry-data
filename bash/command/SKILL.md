---
name: command
description: Guidelines for shell commands. Avoid `cat`, `find`, `grep`, `head`, and `tail`; prohibit piping command output into `head` or `tail` (save it with `tee` instead) and `rm` (use `trash` instead). Use when invoking shell commands via Bash.
user-invocable: false
---

# コマンドのガイドライン

## 非推奨

以下のコマンドは非推奨です。
代わりの手段を使ってください。

- `cat`: `Read`ツールでファイルを読みます。
- `find`: `Glob`ツールか`fd`コマンドを使います。
- `grep`: 検索には`Grep`ツールか`rg`コマンドを使います。
  コマンドの出力をパイプで絞り込むこともなるべく避けて、出力を全て読みます。
- `head`と`tail`: ファイルの一部だけを切り出さずに、`Read`ツールで全て読みます。
  コマンドの出力を切り出すことは、非推奨ではなく禁止です。

## 禁止

### `rm`

`rm`は禁止です。
代わりに`trash`コマンドを使ってください。

別プラグインの[rm-to-trash@konoka](https://github.com/ncaq/konoka/tree/master/plugins/rm-to-trash)を併用していると、
一部の`rm`は自動で`trash`に書き換えられます。
これは再試行を減らすための補助で、複雑なコマンドは書き換えられないので、
書き換えを当てにせず、最初から`trash`で書いてください。

### コマンドの出力を`head`や`tail`で切り出すこと

コマンドの出力をパイプで`head`や`tail`に渡して、一部だけを切り出すことは禁止です。

- `tail`はコマンドが終わるまで何も出力しないので、途中経過が読めなくなります。
- `head`は必要な行数を受け取るとパイプを閉じるので、コマンドがSIGPIPEで途中で止まることがあります。
- 切り捨てた部分は、コマンドを実行し直さないと読めません。

出力は切り出さずにそのまま流して、全て読みます。
出力を後から読み返したい場合は、`tee`でファイルに保存しながら実行して、
保存したファイルを`Read`ツールで読みます。

パイプラインの終了ステータスは最後の`tee`のものになるので、
そのままではコマンドが失敗しても0になります。
コマンドの成否を取り違えないように、
`${PIPESTATUS[0]}`でコマンドの終了ステータスを取り出して、それで終わらせます。

```bash
foo 2>&1 | tee <ファイル名>
exit "${PIPESTATUS[0]}"
```

## コミット

コミットの作成は`commit:commit`スキルに任せてください。
`commit:commit`を経由せずに`git commit`を直接実行する場合も、
コミットメッセージのスタイルは`commit:commit-style`スキルに従います。
