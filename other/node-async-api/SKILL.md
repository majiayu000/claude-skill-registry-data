---
name: node-async-api
description: Prefer async APIs such as node:fs/promises and promisify(execFile) over sync APIs such as readFileSync, writeFileSync, and execFileSync in Node.js. Use when writing or reviewing Node.js code that reads or writes files, runs child processes, or cleans up before the process exits.
user-invocable: false
---

# Node.jsではsync系のAPIを避けてasyncのAPIを使う

Node.jsのコードでは、
`readFileSync`、`writeFileSync`、`execFileSync`のようなsync系のAPIをなるべく使わず、
`node:fs/promises`や`promisify(execFile)`のようなPromiseを返すasyncのAPIを使ってください。
コールバックを受け取る形のAPIも、Promiseを返す形にして`await`します。

sync系のAPIは、処理が終わるまでイベントループを止めます。
その間はタイマー、他のI/Oの完了、シグナルのハンドラが動けません。
サーバなら、その間に届いた全てのリクエストが待たされます。

1回だけ実行するスクリプトでも、asyncのAPIにそろえておけば、
`Promise.all`で並行に実行したり、`AbortSignal`で中断したりする変更が後から楽になります。
sync系のAPIで書いた関数の奥に後からasyncの処理を足すと、
呼び出し元を全てasyncに書き直すことになります。

アプリケーションの本体だけでなく、
CIから呼ぶスクリプトやテストも同じくasyncのAPIにそろえてください。

```typescript
// 避ける
import { execFileSync } from "node:child_process";
import { readFileSync, writeFileSync } from "node:fs";

function writeVersion(file: string): void {
  const version = execFileSync("git", ["describe", "--tags"], { encoding: "utf8" }).trim();
  const content = readFileSync(file, "utf8");
  writeFileSync(file, content.replace(/^version = .*$/m, `version = ${version}`));
}
```

```typescript
// 良い
import { execFile } from "node:child_process";
import { readFile, writeFile } from "node:fs/promises";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

async function writeVersion(file: string): Promise<void> {
  const { stdout } = await execFileAsync("git", ["describe", "--tags"], { encoding: "utf8" });
  const content = await readFile(file, "utf8");
  await writeFile(file, content.replace(/^version = .*$/m, `version = ${stdout.trim()}`));
}
```

## 置き換え先

- `node:fs`の`readFileSync`、`writeFileSync`、`mkdtempSync`、`rmSync`、`renameSync`などは、
  `node:fs/promises`の、名前から`Sync`を除いた関数に置き換えます。
- `openSync`は`node:fs/promises`の`open`に置き換えます。
  返ってくる`FileHandle`は、使い終わったら`close`で閉じます。
- `existsSync`で存在を確かめてから読み書きするのではなく、
  そのまま読み書きして、`ENOENT`のエラーを扱います。
  確かめてから読み書きするまでの間にファイルが変わる競合も避けられます。
- `node:child_process`の`execFileSync`は、`promisify(execFile)`に置き換えます。
  `promisify`した`execFile`は、`stdout`と`stderr`を持つオブジェクトを返します。
  終了コードが0でない時は、同じく`stdout`と`stderr`を持つエラーでrejectします。
- `spawnSync`は`spawn`に置き換えて、
  `node:events`の`once`で子プロセスのイベントを待ちます。
  `once`は待っている間に`error`イベントが起きるとrejectします。

```typescript
import { readFile } from "node:fs/promises";

/** ファイルの中身を返します。ファイルが無ければ`undefined`を返します。 */
async function readOptionalFile(file: string): Promise<string | undefined> {
  try {
    return await readFile(file, "utf8");
  } catch (err) {
    if (err instanceof Error && "code" in err && err.code === "ENOENT") {
      return undefined;
    }
    throw err;
  }
}
```

## 後始末は`process.on("exit")`のハンドラではなく終了する経路の中で`await`する

`process.on("exit")`のハンドラは同期の処理しか実行できません。
ハンドラが返るとすぐにプロセスが終了して、イベントループに残っている処理は捨てられるので、
ハンドラの中で始めたasyncの処理は完了しません。
そのため、そこで後始末をしようとするとsync系のAPIが必要になります。

`exit`のハンドラで後始末をする設計を避けて、
終了する経路の中で後始末を`await`してください。
`try`と`finally`を使えば、失敗した時も後始末できます。

```typescript
// 避ける: 後始末にsync系のAPIが必要になる
process.on("exit", () => {
  rmSync(workDir, { recursive: true, force: true });
});

// 避ける: ハンドラの中で始めたasyncの処理は完了しない
process.on("exit", () => {
  void rm(workDir, { recursive: true, force: true });
});
```

```typescript
// 良い
import { mkdtemp, rm } from "node:fs/promises";
import * as os from "node:os";
import * as path from "node:path";

async function main(): Promise<void> {
  const workDir = await mkdtemp(path.join(os.tmpdir(), "example-"));
  try {
    await run(workDir);
  } finally {
    await rm(workDir, { recursive: true, force: true });
  }
}

await main();
```

途中で`process.exit()`を呼ぶと、`finally`の後始末を待たずに終了します。
失敗を終了コードで伝えたい時は、`process.exit()`を呼ばずに`process.exitCode`を設定して、
残りの処理が無くなってプロセスが自然に終了するのを待ちます。

## `spawn`の`stdio`には`FileHandle`の`fd`を渡す

子プロセスの出力をファイルに向けるために、`openSync`でファイル記述子を得る必要はありません。
`node:fs/promises`の`open`が返す`FileHandle`の`fd`を、`spawn`の`stdio`にそのまま渡せます。
`createWriteStream`のストリームは、`open`イベントが起きるまでファイル記述子を持たないので、
作ってすぐには`stdio`に渡せません。

子プロセスはファイル記述子を引き継ぐので、
子プロセスが起動した後は、親プロセスの側の`FileHandle`を閉じて構いません。

```typescript
import { spawn } from "node:child_process";
import { once } from "node:events";
import { open } from "node:fs/promises";

/** コマンドを切り離して起動し、出力をログファイルに追記させます。PIDを返します。 */
async function startDetached(
  command: string,
  args: readonly string[],
  logPath: string,
): Promise<number> {
  const log = await open(logPath, "a");
  try {
    const child = spawn(command, args, {
      detached: true,
      stdio: ["ignore", log.fd, log.fd],
    });
    // 起動に失敗した時は`error`イベントが起きてrejectします。
    await once(child, "spawn");
    child.unref();
    if (child.pid == null) {
      throw new Error(`failed to start ${command}`);
    }
    return child.pid;
  } finally {
    await log.close();
  }
}
```

## sync系のAPIを使ってよい場合

同期の関数しか受け付けない場所では、sync系のAPIを使うしかありません。
`process.on("exit")`のハンドラや、同期の関数を要求するライブラリのコールバックなどです。
ただし、先にそこで処理をしなくて済む設計にできないかを検討してください。
