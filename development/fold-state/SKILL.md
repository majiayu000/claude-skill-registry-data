---
name: fold-state
description: Carry state through F# code as explicit state transitions with higher-order functions such as List.fold, List.mapFold, and Seq.unfold, or a shared sequential Task fold, instead of mutable variables in loops or hand-written recursion, and build the list of things to do before doing them. Use when writing or reviewing F# code that updates a mutable variable in a loop, writes a recursive helper to carry state, counts or accumulates across iterations, or runs side effects one after another.
user-invocable: false
---

# 持ち回る状態は畳み込みの状態として書く

ループの中で`mutable`な変数を書き換えて持ち回っている状態は、
現在の状態と入力から次の状態と出力を返す関数にして、畳み込みで書いてください。

`mutable`な変数を持ち回ると、状態がどこでどう変わるのかがループの本体の全体に散らばります。
遷移を関数にすれば、状態の変わり方がその関数の戻り値に集まり、
関数だけを取り出して確かめられます。
目的は`mutable`を無くすことではなく、状態の遷移を値として読める形にすることです。

## 形の選び方

まず`fold`や`unfold`のような高階関数で書きます。
当てはまる高階関数が無いときだけ再帰を使い、ループと`mutable`の組み合わせは最後の手段にします。
高階関数で書くと、何が状態でいつ終わるのかが、関数の名前と引数の形に現れます。

- 最後の状態だけが要るなら、`List.fold`を使います。
- 要素ごとの出力も要るなら、`List.mapFold`を使います。
- ページ番号のように前の結果で次の入力が決まり、いつ終わるのかも結果で決まるなら、
  状態から次の要素と次の状態を作る`Seq.unfold`を使います。
  段ごとに`Task`を待つなら、
  [FSharp.Control.TaskSeq](https://github.com/fsprojects/FSharp.Control.TaskSeq)の`TaskSeq.unfoldAsync`を使います。
  例は[fsharp-tasuke:http-client-retry](../http-client-retry/SKILL.md)のページングにあります。
- 条件に合う最初の候補を探すなら、候補の列を遅延させて作って、`Seq.find`や`Seq.tryPick`を使います。
- 要素ごとに副作用を待つなら、後述の逐次の畳み込みを使います。

```fsharp
/// 重複しない名前を与える。2つ目以降にだけ連番を足す。
/// 使用済みの名前は要素から要素へ持ち回る状態なので、mapFoldの状態にする。
let uniqueNames (names: string list) : string list =
    names
    |> List.mapFold
        (fun (used: Set<string>) (name: string) ->
            // 候補は元の名前から始めて、`-2`、`-3`と続ける。使われていない最初の候補を取る。
            let unique =
                Seq.initInfinite (fun index ->
                    if index = 0 then name else $"%s{name}-%d{index + 1}")
                |> Seq.find (fun candidate -> not (Set.contains candidate used))

            unique, Set.add unique used)
        Set.empty
    |> fst
```

## 何をするかを決めてから実行する

何を対象にするかの決定は、実行から分けます。
追加や削除を実行しながら件数を数えるのではなく、
先に対象の一覧を組み立てて、実行はその一覧を回すだけにします。

```fsharp
/// 同期で行うこと。実行する前に、対象の一覧として組み立てる。
type Plan =
    { Additions: string list
      Removals: string list }

let plan (registered: Set<string>) (desired: Set<string>) : Plan =
    { Additions = Set.toList (Set.difference desired registered)
      Removals = Set.toList (Set.difference registered desired) }
```

件数だけを持つ形では、どの対象が選ばれたのかを後から確かめられません。
一覧にしておけば、実行する前に検査でき、テストは副作用なしで一覧を比べられます。
件数が要るなら、一覧の長さから求めます。

## 副作用の逐次の実行は共通の関数へ寄せる

`Task`を1つずつ待ちながら状態を持ち回る処理は、共通の関数へ寄せます。

```fsharp
/// 先頭から順に、前の段を待ってから次の段を走らせて畳み込む。
let foldSequential
    (folder: 'State -> 'T -> Task<'State>)
    (state: 'State)
    (items: 'T list)
    : Task<'State> =
    items
    |> List.fold
        (fun (previous: Task<'State>) item ->
            task {
                let! current = previous
                return! folder current item
            })
        (Task.FromResult state)
```

前の段を待ってから次の段を始めるので、順序が保たれます。
途中で失敗すると、そこで止まって後ろの要素は実行されません。

逐次にするのは、順序に意味がある場合や、前の結果を次が使う場合や、
相手へ同時に負荷を掛けたくない場合です。
`Task.WhenAll`へ変えると、実行の順序と、複数が失敗した時にどの失敗が届くのかが変わります。
並行にしてよい処理は[fsharp-tasuke:bounded-parallel-task](../bounded-parallel-task/SKILL.md)に従います。

## 置き換えで意味を変えない

形を畳み込みに変えても、意味が変われば置き換えは失敗です。
置き換えの前後で以下が変わっていないことを確かめます。

- 実行の順序と、失敗した時にどこで止まるか。
- 例外のスタックトレース。
  例外を`Result`に受けてから後で`raise`で投げ直すと、
  スタックトレースは投げ直した所から始まり、元の失敗の場所が消えます。
  後始末をするだけなら、捕まえずに`finally`へ書きます。
  捕まえた所で投げ直すなら`reraise ()`を使います。
  `task`式のような計算式の`with`の中では`reraise ()`を書けないので、
  `ExceptionDispatchInfo.Capture(error).Throw()`で投げ直します。
- `finally`や`use`の後始末が、失敗した時にも走るか。
- 再帰を残す場合の、再帰の深さ。
  末尾再帰でない再帰は、入力の長さの分だけスタックを使います。
  結果を蓄積する引数を足して末尾再帰にします。

## `mutable`を残してよい場合

以下は畳み込みへ寄せる対象ではありません。
残すときは、理由をコメントに書きます。

- プロセスの全体で共有する、1回だけ立てるフラグ。`Interlocked`と組にします。
- 外部の状態そのものを模す、テストダブルやモック。
- 密な配列への書き込みやメモ化のように、性能のために選んだ可変の構造。
- `StringBuilder`のように、関数の中に閉じていて外へ漏れない、組み立てのための可変の値。

## 欠落と空を分けるときだけ`option`にする

空文字列を値が無いことの印として持ち回ると、
値が無いことと、空文字列という正当な値とを区別できなくなります。
両者が違う意味を持つ場合は、印ではなく`string option`で表します。

テキストの取り出しのように、空文字列が正当な結果である所では、
`option`にしても意味は増えないので、空文字列のままにします。
