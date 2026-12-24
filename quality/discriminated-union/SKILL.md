---
name: discriminated-union
description: Avoid F# discriminated union case name collisions by putting each union in its own module instead of using RequireQualifiedAccess. Use when defining or reviewing F# discriminated unions whose case names collide with other unions.
user-invocable: false
---

# 判別共用体のケース名の衝突はモジュールで分ける

複数の判別共用体が同じ名前のケースを持つときは、
判別共用体をそれぞれ別のモジュールへ入れて名前空間を分けてください。
`[<RequireQualifiedAccess>]`で衝突を避けることはしません。

```fsharp
module Build =
    type Args =
        | Project of path: string
        | Output of path: string

module Run =
    type Args =
        | Project of path: string
        | Arguments of values: string list

let describe (args: Build.Args) : string =
    match args with
    | Build.Project path -> $"project: %s{path}"
    | Build.Output path -> $"output: %s{path}"
```

## 衝突すると後から宣言したケースへ解決される

F#は同じ名前のケースが見える所では、
後から宣言した型のケースが前のものを隠します。
例えば`BuildArgs`と`RunArgs`を同じモジュールに並べて、
どちらにも`Project`のケースを持たせると、
`Project`は後に宣言した`RunArgs`のケースとして解決されます。
型の注釈が無い所では意図しない型として推論され、
`BuildArgs`の注釈がある所では型が合わずにコンパイルが通りません。

モジュールで分ければ、
`Build.Project`と`Run.Project`のように修飾してどちらのケースかを選べます。
モジュールの中では修飾せずに書けます。

## `RequireQualifiedAccess`を使わない理由

`[<RequireQualifiedAccess>]`を付けても、ケースは隠れなくなります。
しかしFCS(F#のコンパイラサービス)の名前の簡略化の検査は、この属性を考慮しません。
属性のために省略するとコンパイルが通らなくなる修飾まで、冗長な修飾として報告します。

この検査はFSACがエディタで出すFSAC0002(冗長な修飾子)の元で、
[fsharp-lsp](https://github.com/ncaq/konoka/tree/master/plugins/fsharp-lsp)もこの診断を有効にしています。
診断に従って修飾を外すとコンパイルが通らなくなり、
診断を無視すると誤った報告がずっと残ります。
この診断をリントとして検査しているプロジェクトでは、リントが通りません。
リントについては[fsharp-tasuke:analyzer-lint](../analyzer-lint/SKILL.md)にあります。
