---
name: secret-file-external-path
description: Declare module options that take the path of a secret file with `lib.types.externalPath` (or `lib.types.nullOr lib.types.externalPath` when optional) instead of `lib.types.path` or `lib.types.str`, so that passing a path literal, which would be copied into the world-readable Nix store, becomes a type error, and hand the file to NixOS system services with `LoadCredential`. In home-manager modules, fall back to `lib.types.str` only when the option must accept paths that are expanded at runtime. Use when defining, modifying, or reviewing a NixOS or home-manager module option for a password file, token file, API key file, or private key, or when wiring such a file into a systemd service.
user-invocable: false
---

# 秘密ファイルのパスは`lib.types.externalPath`で受ける

パスワードやAPIキーのような秘密を書いたファイルのパスを受けるオプションは、
`lib.types.externalPath`で宣言してください。
省略できるオプションは`lib.types.nullOr lib.types.externalPath`にします。

```nix
{
  options.services.example.apiKeyFile = lib.mkOption {
    type = lib.types.externalPath;
    example = "/run/secrets/example-api-key";
    description = "APIキーを書いたファイルのパス。";
  };
}
```

`/nix/store`は全てのユーザが読めます。
`./secret`のようなパスリテラルは、
文字列に補間されたりderivationから参照されたりした時点で、
指しているファイルごと`/nix/store`へコピーされます。
秘密ファイルのパスを受けるオプションにパスリテラルを渡せると、
設定を書いた人が気付かないうちに、秘密が誰でも読める場所に置かれます。

`lib.types.externalPath`は、`/nix/store`の外にあるファイルのための型です。
`/nix/store`の外を指す絶対パスの文字列だけを受理するので、
パスリテラルを直接渡す事故が評価時の型エラーになります。

渡す値は、NixOSのsops-nixやagenixがホストの上に置くファイルのパスのような、
実行時に存在する絶対パスの文字列です。

## 他の型では足りない理由

値の種類ごとの、それぞれの型の受理と拒否は以下の通りです。

| 渡す値                       | `str` | `path` | `externalPath` |
| ---------------------------- | ----- | ------ | -------------- |
| パスリテラル                 | 拒否  | 受理   | 拒否           |
| 実行時のパスの文字列         | 受理  | 受理   | 受理           |
| 相対パスの文字列             | 受理  | 拒否   | 拒否           |
| 空文字列                     | 受理  | 拒否   | 拒否           |
| `/nix/store`の下を指す文字列 | 受理  | 受理   | 拒否           |

- `lib.types.path`はパスリテラルを受理します。
  型がコピーを起こすわけではありませんが、
  受けた値をユニットの設定に補間した所で`/nix/store`へコピーされます。
- `lib.types.str`はパスリテラルを拒否しますが、
  相対パスも空文字列も`/nix/store`の下のパスも受理します。
  相対パスや空文字列の誤りは、早くてもサービスの起動時まで見つかりません。
  `/nix/store`の下のパスは、ファイルが実在して読めるのでサービスがそのまま動き、
  起動しても見つかりません。
  秘密が誰でも読める場所に置かれたまま、気付かずに使い続けることになります。

## home-managerのモジュールで受ける場合

home-managerのモジュールのオプションも、
絶対パスの文字列を受ければ足りるなら`lib.types.externalPath`で宣言します。

ただしhome-managerでは、実行時に展開される書き方を含むパスが渡されることがあります。
例えばagenixのhome-managerのモジュールの既定のパスは、
`${XDG_RUNTIME_DIR}/agenix/example`のような展開される前の文字列です。
`/`で始まらないので、`lib.types.externalPath`は絶対パスではないとして拒否します。

そのようなパスも受ける必要があるオプションは、`lib.types.str`で宣言します。
パスリテラルは`lib.types.str`でも拒否できます。
相対パスや`/nix/store`の下のパスは評価時に見つからなくなるので、
`lib.types.str`を選んだ理由をコメントに書いてください。

## 型で防げないこと

`lib.types.externalPath`が検査するのは、
渡された値が`/nix/store`の外を指す絶対パスの文字列であることだけです。
秘密が`/nix/store`に入らないことを保証する型ではありません。
以下は型では止められないので、設定を書く時とレビューする時に別に確かめます。

- `"${./secret}"`のように補間してから渡す。
  値は型エラーで拒否されますが、
  補間した時点でファイルは既に`/nix/store`へコピーされています。
- `builtins.readFile`などで中身を読み取り、別のオプションの文字列に入れる。
- flakeのリポジトリに平文の秘密ファイルを置く。
  flakeのソースはツリーごと`/nix/store`へコピーされるので、
  どこからも参照していなくても入ります。
- `/nix/store`の中を指すシンボリックリンクのパスを文字列で渡す。

モジュールを実装する側も、受けたパスの中身を評価時に読まないでください。
パスは文字列のまま、実行時にファイルを読む所まで運びます。

## サービスへは`LoadCredential`で渡す

NixOSのシステムサービスでは、受けたパスをサービスの実行ユーザに直接読ませずに、
systemdの`LoadCredential`で渡します。

```nix
{
  config,
  lib,
  utils,
  ...
}:
let
  cfg = config.services.example;
in
{
  config = lib.mkIf cfg.enable {
    systemd.services.example.serviceConfig = {
      DynamicUser = true;
      LoadCredential = [ "api-key:${cfg.apiKeyFile}" ];
      ExecStart =
        utils.escapeSystemdExecArgs [
          (lib.getExe cfg.package)
          "--listen"
          cfg.listen
          "--api-key-file"
        ]
        + " \${CREDENTIALS_DIRECTORY}/api-key";
    };
  };
}
```

systemdがサービスの起動時にファイルを読み取り、
サービスのユーザだけが読める場所に置いて、
その場所を環境変数の`CREDENTIALS_DIRECTORY`で伝えます。
元のファイルはrootだけが読める権限のままでよく、
サービスのユーザのために権限を緩める必要がありません。

`systemd-dynamic-user`スキルに従って`DynamicUser`で動かすサービスでは、
ユーザが起動時に割り当てられるので、
元のファイルの所有者をサービスのユーザに合わせておくことができません。
`LoadCredential`なら、この場合もそのまま渡せます。

この節と次の節の例は、NixOSのモジュールのものです。
home-managerのモジュールへそのまま写しても動きません。
`utils`はNixOSがモジュールに渡す引数で、home-managerは渡しません。
ユーザサービスを定義する場所も、
`systemd.services.<名前>.serviceConfig`ではなく`systemd.user.services.<名前>.Service`です。

## `ExecStart`の引数のエスケープ

`ExecStart`の引数は`utils.escapeSystemdExecArgs`でエスケープします。
systemdは`ExecStart`の中の`%`を指定子として、
`$`を環境変数の参照として解釈するので、
オプションの値をそのまま並べると、
値に含まれるこれらの文字が別の文字列に展開されるためです。

`utils.escapeSystemdExecArgs`は、`%`を`%%`に、`$`を`$$`に置き換えます。
`${CREDENTIALS_DIRECTORY}`まで一緒に渡すと、
`$${CREDENTIALS_DIRECTORY}`になって、環境変数として展開されなくなります。
systemdに展開させる`${CREDENTIALS_DIRECTORY}`だけはエスケープの対象から外して、
上の例のように後ろへ文字列として連結してください。
Nixの文字列の中では、Nixに補間されないように`\${CREDENTIALS_DIRECTORY}`と書きます。

## パスに含まれる改行と`%`

`lib.types.externalPath`は、改行や`%`を含む文字列も受理します。
NixOSはユニットの設定値をエスケープせずに書き出すので、以下のように壊れます。

- 改行を含むパスは、ユニットに別の行を足します。
- `LoadCredential`のパスの`%`は、systemdの指定子として解釈されます。
  指定子として解決できないと、その行は無視されて、
  クレデンシャルが渡されないままサービスが起動します。

値を設定するのはホストの管理者自身なので、権限の境界を越える問題ではありません。
誤った値を評価時に見つけたい時は、
`lib.types.addCheck lib.types.externalPath (path: !lib.hasInfix "\n" path)`で改行を含む値を拒否して、
`LoadCredential`に補間する前に`lib.replaceStrings [ "%" ] [ "%%" ]`で`%`をエスケープします。
