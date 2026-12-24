---
name: bounded-parallel-task
description: Run a variable number of F# Tasks concurrently with a bounded degree of parallelism using Parallel.ForEachAsync over thunks, stopping at the first failure and naming the failed item, and reserve SemaphoreSlim-based run-everything aggregation for when the full list of failures is the goal. Use when writing or reviewing F# code that fetches or processes many items in parallel, limits concurrency, or tests the degree of parallelism.
user-invocable: false
---

# 並列の処理は同時実行数を絞って最初の失敗で止める

F#で多数の`Task`を並列に走らせるときは、
`Parallel.ForEachAsync`で同時実行数を絞り、最初の失敗で止めてください。
`SemaphoreSlim`を自分で書いて全件を走らせ切る形は、
全件の成否の一覧そのものが求められている場合だけに使います。

## 件数と失敗した時の要求で形を選ぶ

決まった少数の取得なら、同時実行数を絞る必要はありません。
`task`式で先に束縛してから受け取れば、同時に進みます。

```fsharp
task {
    // 束縛した時点でどちらも動き始めるので、待つ時間は長い方の1回分になる。
    let userTask = fetchUser id
    let ordersTask = fetchOrders id
    let! user = userTask
    let! orders = ordersTask
    return user, orders
}
```

`let! user = fetchUser id`のように呼び出しをそのまま`let!`で受けると、
1つ目が終わってから2つ目が始まります。

件数が決まっておらず、相手のサーバや手元の資源へ負荷を掛ける場合に、同時実行数へ上限を付けます。

## 上限を付けるときは`Parallel.ForEachAsync`を使う

```fsharp
/// 失敗した処理の名前と、その失敗。
exception WorkFailed of name: string * error: exn

/// 名前付きの処理を同時実行数を絞って走らせ、結果を入力の並びで返す。
/// 失敗した処理があれば新しい処理を始めず、失敗した処理の名前を添えて送出する。
/// 複数が失敗した時に届くのは、そのうち1つだけになる。
let runBounded
    (degree: int)
    (works: (string * (CancellationToken -> Task<'T>)) list)
    : Task<'T list> =
    task {
        let works = Array.ofList works
        let results = Array.zeroCreate works.Length

        do!
            Parallel.ForEachAsync(
                seq { 0 .. works.Length - 1 },
                ParallelOptions(MaxDegreeOfParallelism = degree),
                fun index token ->
                    let name, work = works[index]

                    ValueTask(
                        task {
                            try
                                let! result = work token
                                results[index] <- result
                            with error ->
                                return raise (WorkFailed(name, error))
                        }
                    )
            )

        return List.ofArray results
    }
```

- 処理は開始済みの`Task`の列ではなく、呼ぶと`Task`を返す関数の列で渡します。
  `Task`は作った時点で動き始めるので、
  開始済みの`Task`の列を渡すと、上限を掛ける前に全件が同時に走っています。
- `Parallel.ForEachAsync`は結果を返しません。
  結果を入力の並びで返すには、添字で結果の配列へ書き込みます。
- 失敗には対象の名前を添えます。
  元の例外だけでは、どの対象で失敗したのかが分からないことがあります。
- 1件が失敗すると、新しい処理は始まらず、本体へ渡されるトークンが取り消されます。
  走っている処理が終わるのを待ってから、失敗が呼び出し元へ届きます。
  処理がキャンセルに対応できるなら、トークンを渡して打ち切らせます。
  対応できない処理は最後まで待たれるので、そのことをドキュメントコメントに書きます。
- 同時実行数は、詰まる所が相手のサーバなのか、手元のCPUやディスクなのかで決めます。
  決めた理由を定数のコメントに書きます。

## 全件の成否が要るときだけ走らせ切る

検査で全ての違反を一度に並べたい場合や、成功した分だけでも成果として使える場合は、
`SemaphoreSlim`で同時実行数を絞って全件を走らせ、対象ごとの成否を集めます。

```fsharp
/// 名前付きの処理を同時実行数を絞って全て走らせ、対象ごとの成否を入力の並びで返す。
let runAllBounded
    (degree: int)
    (works: (string * (unit -> Task<'T>)) list)
    : Task<(string * Result<'T, exn>) list> =
    task {
        use gate = new SemaphoreSlim(degree)

        let! results =
            works
            |> List.map (fun (name, work) ->
                task {
                    do! gate.WaitAsync()

                    try
                        try
                            let! result = work ()
                            return name, Ok result
                        with error ->
                            return name, Error error
                    finally
                        gate.Release() |> ignore
                })
            |> Task.WhenAll

        return List.ofArray results
    }
```

1件でも失敗すると成果物の全体が使えない一括の生成では、こちらを使いません。
失敗を集めるために残りを走らせても、待つ時間が延びるだけです。

## 後始末で本来の失敗を消さない

失敗した時に走る後始末や整形が例外を出すと、
それが元の失敗を上書きして、どの対象がなぜ失敗したのかが消えます。
後始末の失敗は警告として出すに留めて、元の失敗をそのまま届けます。

## 並列度をテストする

全ての処理を`TaskCompletionSource`で止めておいて、同時に動いている数の最大を観測します。
止めておけば、同時に動き始めた処理は全て動いたままになるので、
最大の同時実行数をそのまま観測できます。

```fsharp
let degree = 2
let inFlight = ref 0
let observed = ConcurrentQueue<int>()
let release = TaskCompletionSource()
let reachedDegree = TaskCompletionSource()

let work (index: int) (_: CancellationToken) : Task<int> =
    task {
        let current = Interlocked.Increment inFlight
        observed.Enqueue current

        if current = degree then
            reachedDegree.TrySetResult() |> ignore

        do! release.Task
        Interlocked.Decrement inFlight |> ignore
        return index
    }

let running = runBounded degree (List.init 5 (fun index -> $"work%d{index}", work index))

try
    // 直列へ退行するとdegreeに到達せず永久に待つので、時間を区切って失敗にする。
    do! reachedDegree.Task.WaitAsync(TimeSpan.FromSeconds 30.0)
finally
    // 到達していなくても止めていた処理を解放して、後続の待ちを残さない。
    release.SetResult()

let! results = running
```

- 待ちには上限を付けます。
  直列に実行する形へ退行すると、同時実行数が上限に到達せずに永久に待つので、
  ハングではなく失敗として現れるようにします。
- `observed`の最大が`degree`と等しいことと、
  `results`が終わった順ではなく入力の並びになっていることを確かめます。
- 同時に動いている数は複数の処理が同時に書き換えるので、`Interlocked`で数えます。
