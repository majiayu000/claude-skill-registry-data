---
name: analyzer-lint
description: Run F# analyzers built on FSharp.Analyzers.SDK as a lint, fix or narrowly suppress their diagnostics, and reproduce FSAC editor diagnostics such as unused opens in CLI. Use when an F# analyzer lint fails, when suppressing an analyzer diagnostic, or when adding analyzers to an F# project.
user-invocable: false
---

# F#アナライザーによるリント

F#のリントは、
[FSharp.Analyzers.SDK](https://github.com/ionide/FSharp.Analyzers.SDK)で書かれたアナライザーで行います。
[G-Research.FSharp.Analyzers](https://github.com/G-Research/fsharp-analyzers)や
[Ionide.Analyzers](https://github.com/ionide/ionide-analyzers)のようなルール集を、
CLIの`fsharp-analyzers`で実行します。
MSBuildのアダプタのFSharp.Analyzers.Buildを入れたプロジェクトには、
解析を実行する`AnalyzeFSharpProject`ターゲットが加わります。

## 実行する

プロジェクトがアナライザーを導入している場合は、
READMEやCIの設定に書かれた入口から実行します。
入口が無ければ、プロジェクトを指定して`AnalyzeFSharpProject`ターゲットを実行します。

```console
dotnet msbuild src/MyApp /t:AnalyzeFSharpProject -warnaserror
```

`-warnaserror`を付けてください。
FSharp.Analyzers.Buildは既定でCLIを`ContinueOnError`で起動するので、
アナライザーが報告したエラーはMSBuildの上では警告になり、
付けないと違反があっても失敗になりません。

## 違反を直す

リントの違反は、まずコードを直して解消します。

ルール集のバグや、ライブラリのAPIの都合でその書き方しかできない場合のように、
正当な理由があるときだけ抑制します。
抑制は該当する行だけを、
FSharp.Analyzers.SDKの抑制コメントで行い、
直前のコメントに理由を書きます。

```fsharp
// valueというフィールドの型がケースによって違うので、このままでは構造体にできない。
// このライブラリは判別共用体のフィールド名をヘルプの表記に使うため、
// 構造体にするためにフィールド名を変えるとヘルプの表記が崩れる。
// fsharpanalyzer: ignore-line-next IONIDE-012
type Args =
```

同じ行に書く`ignore-line`もあります。
ファイル全体を対象にする`ignore-file`や範囲を対象にする`ignore-region-start`、
プロジェクトの設定でルールを外す`--exclude-analyzers`は、
抑制の範囲が広がるので使いません。

## エディタの診断とリントの関係

FSAC(fsautocomplete)は、
未使用のopen(FSAC0001)、冗長な修飾子(FSAC0002)、未使用の宣言(FSAC0003)を、
エディタの診断として出します。
[fsharp-lsp](https://github.com/ncaq/konoka/tree/master/plugins/fsharp-lsp)を使っていれば、
Claude Codeのセッションにもこの診断が届きます。
これらは`dotnet build`の警告にも、上のルール集の検査にも含まれません。

プロジェクトによっては、
FSACと同じ検査を自作のアナライザーで再現して、リントとして検査しています。
その場合は、LSPクライアントの設定次第でエディタが何も出していなくても、
リントが落ちることがあります。
FSACの診断が出たら、リントの対象でなくても直してください。

## 導入する

F#のプロジェクトへアナライザーを導入するときや、
FSACの診断をリントで再現するときは、
[setup.md](./setup.md)の手順と注意点に従ってください。
