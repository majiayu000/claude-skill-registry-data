---
name: avoid-let
description: Avoid let in TypeScript/JavaScript. Extract the computation of a value into a function and bind its result with const. Use when writing or reviewing code that declares variables with let, such as assigning inside try/catch or if/else, tracking the current item while walking a chain in a loop, or holding a temporary directory set up in beforeEach.
user-invocable: false
---

# `let`を避けて関数の結果を`const`で受ける

`let`を使いたくなったら、値を求める処理を関数に分けて、その結果を`const`で受けてください。

`let`で宣言した変数は後から代入し直せるので、
読み手は値がどこで決まるかを、代入している箇所を全て探して追う必要があります。
関数に分ければ値は戻り値の1箇所で決まり、
関数の名前がその値の意図も表します。
型も戻り値から推論されるので、`let config: Config | undefined;`のような宣言だけの型注釈も要りません。

```typescript
// 避ける
let config: Config | undefined;
try {
  config = await fetchConfig(url);
} catch (err) {
  if (!(err instanceof NotFoundError)) {
    throw err;
  }
}

// 良い
async function findConfig(url: URL): Promise<Config | undefined> {
  try {
    return await fetchConfig(url);
  } catch (err) {
    if (err instanceof NotFoundError) {
      return undefined;
    }
    throw err;
  }
}
const config = await findConfig(url);
```

`try`の中では`return await`と書きます。
`await`を付けずにPromiseをそのまま返すと、その失敗を`catch`で捕まえられません。

`catch`で`undefined`に変えるのは、設定が無いことのように想定している失敗だけです。
他の例外は握り潰さずに、そのまま上に投げます。

宣言の時に初期値を与えて、その後に代入し直さない`let`は、`const`に書き換えるだけで済みます。
ESLintの`prefer-const`ルールでも検出できます。
このスキルが扱うのは、`prefer-const`では検出されない、
宣言とは別のブロックで代入する`let`や、何度も代入し直す`let`です。

## 直し方

- `try`の結果を受ける`let`は、`try`ごと関数に分けて、`try`と`catch`のそれぞれから値を`return`します。
  上の例がこれです。
- 条件によって値を変える`let`は、条件演算子にするか、`if`や`switch`の分岐ごとに`return`する関数に分けます。
- 親や原因を順に辿るループで、今の対象を持ち越す`let`は、再帰する関数の引数にします。
- テストの`beforeEach`で一時ディレクトリなどを入れておく`let`は、作って渡して後始末までする関数にします。
- ループで値を積み上げる`let`は、[avoid-for](../avoid-for/SKILL.md)に従って高階関数で書きます。

`let`を`const`の配列やオブジェクトに置き換えて中身を書き換えるのは、
再代入を変更に言い換えただけなので避けます。

### 順に辿るループ

親や原因を順に辿るループで、今どこを見ているかのように反復の間で変わる値は、
`let`で持ち越さずに、再帰する関数の引数で次の呼び出しに渡します。
辿る段数が少ない処理なら、再帰の深さは問題になりません。

```typescript
// 避ける
function rootCause(err: unknown): unknown {
  let current = err;
  while (current instanceof Error && current.cause != null) {
    current = current.cause;
  }
  return current;
}

// 良い
function rootCause(err: unknown): unknown {
  return err instanceof Error && err.cause != null ? rootCause(err.cause) : err;
}
```

### テストの前準備

`beforeEach`で代入する`let`は、型の上では`string`でも、代入される前は`undefined`です。
コンパイラはコールバックの中での代入前の使用を検出できません。
テストを並行に実行すると、他のテストの`beforeEach`に値を上書きされることもあります。

前準備と後始末を1つの関数にまとめて、値は引数で渡します。
前準備と後始末が対になり、必要なテストだけが一時ディレクトリを作ります。

```typescript
// 避ける
let dir: string;
beforeEach(async () => {
  dir = await mkdtemp(path.join(os.tmpdir(), "test-"));
});
afterEach(async () => {
  await rm(dir, { recursive: true, force: true });
});

test("writes the file", async () => {
  await writeFile(path.join(dir, "a.txt"), "a");
  expect(await readFile(path.join(dir, "a.txt"), "utf8")).toBe("a");
});

// 良い
async function withTempDir<T>(f: (dir: string) => Promise<T>): Promise<T> {
  const dir = await mkdtemp(path.join(os.tmpdir(), "test-"));
  try {
    return await f(dir);
  } finally {
    await rm(dir, { recursive: true, force: true });
  }
}

test("writes the file", async () => {
  await withTempDir(async (dir) => {
    await writeFile(path.join(dir, "a.txt"), "a");
    expect(await readFile(path.join(dir, "a.txt"), "utf8")).toBe("a");
  });
});
```

## `let`を使ってよい場合

以下の場合は`let`を使って構いません。

- イベントのコールバックのように呼び出し方を自分で決められず、
  呼び出しをまたいで変わり続ける状態を持つ必要がある場合。
  その`let`はクロージャの中に閉じ込めて、外から書き換えられないようにします。
- 関数の呼び出しや再帰が性能のボトルネックになっていると、計測して確認できた場合。
  確認できていなければ可読性を優先します。

既存のコードにある`let`を、一度に書き換える必要はありません。
新しく書くコードで`let`を避け、既存の`let`は変更のついでに置き換えていきます。
