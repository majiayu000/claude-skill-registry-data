---
name: closed-variant
description: Model a closed set of target or operation kinds as an F# discriminated union with per-case payloads, shared by every place that constructs it such as individual commands and a batch manifest, instead of a kind string plus optional fields. Use when designing or reviewing F# code where several entry points build the same kinds of targets and dispatch on the kind.
user-invocable: false
---

# 閉じた種別の集合は判別共用体で表して共有する

生成の対象や操作の種別が決まった集合で、種別ごとに引数の形が違うときは、
ケースごとに引数を持つ判別共用体で表してください。
個別のコマンドと一括で実行するマニフェストとテストのように、
組み立てる場所が複数あっても、同じ型を共有します。

種別を文字列や列挙型で持って、引数を任意の項目のレコードにすると、
要る引数が欠けていることも、余分な引数が付いていることも、型では止められません。
判別共用体にすれば、種別と引数の対応が型の定義の1箇所に閉じます。

```fsharp
/// 書き出す対象。出力先のファイルのパスの種類を型引数に取る。
type Target<'File> =
    | Page of name: string * output: 'File
    | Table of name: string * markdownOutput: 'File * jsonOutput: 'File
    | Index of output: 'File
```

## 使う条件

- 種別の集合が閉じていて、種別を足すことがコードの変更である場合に使います。
  外部の設定やプラグインで種別が増える場合は、判別共用体では受けられません。
- ケースごとに引数の形や処理が違う場合に効きます。
  引数も処理も同じで名前だけが違うなら、一覧のデータで足ります。
- 組み立てる場所が複数ある場合に効きます。
  1箇所でしか組み立てないなら、共有する相手がありません。

## 種別ごとの分岐は型の隣へ集める

表示に使う名前、パスの解決、書き出しのように種別で分岐する関数は、
型を定義したモジュールへ集めます。
組み立てる場所が増えても、種別の意味を決める場所は増えません。

```fsharp
/// 失敗の報告に使う対象の表示名。
let targetName (target: Target<'File>) : string =
    match target with
    | Page(name = name)
    | Table(name = name) -> name
    | Index _ -> "index"
```

## 段階の違いは型引数で表す

マニフェストにはルートからの相対パスで対象を書き、
書き出すのはルートを足して絶対パスにしてから、というように、
同じ対象でも変換の前と後を区別したいことがあります。
上の`Target<'File>`のようにパスの種類を型引数に取ると、
マニフェストは`Target<IRelativeFilePath>`を、
書き出す関数は`Target<IAbsoluteFilePath>`を扱うことになり、
ルートを足し忘れた対象を書き出しへ渡すとコンパイルが止まります。
パスの型は[fsharp-tasuke:typed-path](../typed-path/SKILL.md)にあります。

## 網羅性の検査が止めるものと止めないもの

判別共用体にしただけでは、ケースを足した時の漏れが全て止まるわけではありません。

全てのケースを並べた`match`にケースを書き忘れると、FS0025の警告になります。
警告のままでは見逃すので、fsprojで`TreatWarningsAsErrors`を有効にして、ビルドを止めます。

ワイルドカードのある`match`は止まりません。
一部のケースだけを取り出す`match`でも、`_`で残りを落とさずに、除くケースを並べます。
ケースを足した時に、取り出すのか除くのかをコンパイラに問われるようになります。
ケースが多くて並べられないときは、`_`で落としてよい理由をコメントに書きます。

```fsharp
/// ページの出力先だけを取り出す。
let pageOutputs (targets: Target<'File> list) : 'File list =
    targets
    |> List.choose (function
        | Page(output = output) -> Some output
        | Table _
        | Index _ -> None)
```

以下は型では保証されないので、別の手段で保ちます。

- 対応するサブコマンドを足すこと。
  コマンドライン引数は別の判別共用体なので、
  対象の種別を足しても、サブコマンドを足すことはコンパイラに迫られません。
  対応はコメントとテストで保ちます。
  コマンドライン引数は[fsharp-tasuke:cli-argument](../cli-argument/SKILL.md)にあります。
- マニフェストへ対象を登録すること。
  足した種別の対象が1件も無いマニフェストも、コンパイルは通ります。
  漏れを見つけたい種類の対象には、
  外部の一覧と突き合わせるテストや検査のコマンドを別に置きます。
