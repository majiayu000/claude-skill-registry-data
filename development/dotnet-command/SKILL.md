---
name: dotnet-command
description: Run dotnet build, test, and run for F# projects with an explicit target and the right argument separator, format F# with fantomas on the project's .NET SDK, and regenerate the Nix NuGet lock file after changing package references. Use when running or suggesting dotnet CLI commands, formatting F# code, adding fantomas to treefmt or a Nix devShell, or changing NuGet dependencies in F# projects.
user-invocable: false
---

# dotnetコマンド

## ビルドとテストの対象を指定する

`dotnet build`や`dotnet test`は、
引数を省くとカレントディレクトリのプロジェクトファイルかソリューションファイルを対象にします。
カレントディレクトリにどちらも無いときや、複数あるときはエラーになります。

リポジトリにソリューションファイル(`.sln`や`.slnx`)があれば、それを対象にできます。
無ければプロジェクトのディレクトリかプロジェクトファイルを指定します。
どちらの形で実行しているかは、READMEやCIの設定に合わせてください。

```console
dotnet build src/MyApp
dotnet test test/MyApp.Test
```

`dotnet test`はテストのプロジェクトと、それが参照するプロジェクトをビルドしてから実行します。
テストの前に`dotnet build`を別に実行する必要はありません。

## プログラムを実行する

```console
dotnet run --project src/MyApp -- <プログラムへの引数>
```

- `--`より後ろの引数がプログラムへ渡ります。
  `--`を挟まないと、`dotnet run`自身のオプションとして解釈されることがあります。
- `dotnet run`はプロジェクトが`RunWorkingDirectory`を設定していなければ、
  呼び出したディレクトリでプログラムを起動します。
  引数の相対パスはプロジェクトのディレクトリではなく、呼び出した場所が基準になります。
- `dotnet run`は構成を指定しないとDebugでビルドします。
  重い処理を実行するときは`--configuration Release`を付けます。
  プロジェクトファイルで既定の構成をReleaseへ変えることはしません。
  MSBuildからは`dotnet run`からの呼び出しを見分けられないので、
  `dotnet build`や`dotnet test`やリントまでReleaseになってしまうためです。

## フォーマット

F#のコードは[Fantomas](https://fsprojects.github.io/fantomas/)で整形します。
プロジェクトがtreefmtへfantomasを組み込んでいれば、
`nix fmt`で他の言語のファイルと一緒に整形します。
Fantomasの設定は`.editorconfig`から読まれます。

[editorconfig-checker](https://github.com/editorconfig-checker/editorconfig-checker)を併用するときは、
F#のファイルに`indent_size`を設定しません。
Fantomasの標準のスタイルはレコードの欄やリストの要素を開き括弧の直後へ縦に揃えるので、
インデントの幅の倍数にならない行が生じて、検査に引っかかるためです。
`indent_size`が無ければ、Fantomasは自身の既定のインデントの幅で整形します。

```editorconfig
[*.{fs,fsi,fsx}]
indent_size = unset
```

### NixではFantomasを動かすSDKをプロジェクトに揃える

nixpkgsのfantomasは、起動した時に`PATH`の上で最初に見つかった`dotnet`のSDKで動きます。
`dotnet`が見つからなければ、nixpkgsの既定のSDKで動きます。
treefmtを通す場合も、devShellで直接実行する場合も、
プロジェクトのSDKの`dotnet`が先に見つかるようにします。

- treefmt-nixのfantomasには、プロジェクトのSDKを`programs.fantomas.dotnet-sdk`で渡します。
  渡したSDKが`PATH`の先頭へ置かれます。
  渡さないと、nixpkgsの既定のSDKが置かれます。
- devShellには、fantomasとプロジェクトのSDKの両方を入れます。
  SDKの`dotnet`が`PATH`にあるので、直接実行するfantomasもプロジェクトのSDKで動きます。
  overlayでfantomasを作り直す必要はありません。

SDKのパッケージは`let`で1回だけ束縛して、
パッケージの定義とtreefmtとdevShellと`DOTNET_ROOT`へ同じ束縛を渡します。
箇所ごとにパッケージを書くと、SDKを上げる時に1箇所を直し忘れても、何も言われずに食い違います。
以下はflake-partsの`perSystem`のうち、関わる部分だけの例です。

```nix
let
  dotnet-sdk = pkgs.dotnet-sdk_10;
in
{
  treefmt.config.programs.fantomas = {
    enable = true;
    inherit dotnet-sdk;
  };

  devShells.default = pkgs.mkShell {
    buildInputs = [
      dotnet-sdk
      pkgs.fantomas
    ];
    env.DOTNET_ROOT = "${dotnet-sdk}/share/dotnet";
  };
}
```

揃える目的は、整形の結果を揃えることではなく、Fantomasが起動できることです。
Fantomasは自身に同梱したコンパイラで構文を解析するので、
整形の結果を決めるのはFantomasのバージョンと`.editorconfig`で、SDKのバージョンではありません。
一方でFantomasは、自身が対象にするフレームワークより古いランタイムでは起動できません。
既定のSDKのままにしておくと、
nixpkgsのFantomasが対象にするフレームワークが上がった時に、`nix fmt`が起動に失敗します。

devShellの外でfantomasを直接実行すると、
ホストにある別のSDKの`dotnet`が先に見つかることがあります。
整形は`nix fmt`かdevShellの中から実行します。

## NuGetの依存をNixでロックしている場合

nixpkgsの`buildDotnetModule`でビルドするプロジェクトは、
NuGetの依存を`nugetDeps`に渡すロックファイル(`deps.json`など)へ記録しています。
Nixのサンドボックスの中ではNuGetからパッケージを取得できないので、
fsprojの`PackageReference`を追加したり変更したりしたら、
ロックファイルを生成し直さないとNixのビルドが失敗します。

プロジェクトがロックファイルを更新するコマンドを用意していれば、それを使います。
無ければパッケージの`fetch-deps`が作るスクリプトを実行します。

```console
"$(nix build --no-link --print-out-paths .#<パッケージ名>.fetch-deps)" deps.json
```

flakeでは`nugetDeps`のパスがnix storeの中のパスになり、
スクリプトが書き出し先を知れないので、
書き出し先のパスを引数で渡します。
