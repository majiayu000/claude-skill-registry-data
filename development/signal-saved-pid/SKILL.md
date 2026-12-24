---
name: signal-saved-pid
description: Before sending a signal to a saved PID, confirm that the process is still running and is the same process that was saved, because an exited process's PID may be reused by an unrelated one. Keep a PID file only while the process runs, send the signal only when the file exists and holds the saved PID, and handle ESRCH separately from other `kill` failures such as EPERM. Use when saving a PID to a file or state and later stopping or signaling that process, such as background workers, daemons, or CI post steps.
user-invocable: false
---

# 保存したPIDへシグナルを送る前に同じプロセスか確かめる

起動したプロセスのPIDを保存しておいて、後でそのPIDへシグナルを送るときは、
そのプロセスがまだ動いていて、保存したときと同じプロセスであることを確かめてから送ってください。

プロセスが先に終了していると、そのPIDはOSによって無関係なプロセスに再利用されているかもしれません。
保存したPIDへ無条件にシグナルを送ると、その無関係なプロセスを止めかねません。
CIのセルフホステッドランナーのように、多くのプロセスを起動し続けるマシンでは特に起こりえます。

## 動いている間だけPIDファイルを置く

起動されたプロセスは、動き始めたら自分のPIDをPIDファイルに書き、動いている間だけ置いておきます。

PIDファイルは、実行するユーザだけが書けるディレクトリに置きます。
他のユーザも書ける場所に置くと、PIDファイルを作られたり書き換えられたりして、
中身が一致することを確かめる意味が無くなるためです。

自分から終了するときは、終了する前にPIDファイルを消します。
シグナルを受けて後始末をしてから終了する場合も同じです。
PIDファイルが残ったまま終了すると、
その後で同じPIDを再利用したプロセスを、動いている対象だと取り違えるためです。

シグナルの既定の動作で終了したときのように、自分で消せずに終了した場合は、
シグナルを送った側が後でPIDファイルを消します。

## PIDファイルの中身が一致するときだけ送る

シグナルを送る側は、PIDファイルがあり、その中身が保存したPIDと一致するときだけ送ります。

- PIDファイルが無ければ、対象は既に終了しているので、何も送りません。
- 中身が保存したPIDと違えば、同じ場所に別の起動がPIDを書いたものなので、送らずに警告を残します。

保存するPIDは、PIDファイルを書くプロセス自身のPIDにします。
`sh -c`や`npm run`のようなラッパーを挟んで起動すると、
起動した側が受け取るのはラッパーのPIDで、PIDファイルの中身と一致することが無いので、
シグナルを一度も送れなくなります。

## `kill`の失敗を原因ごとに分ける

シグナルを送る`kill`の失敗を、全て既に終了していたとみなしてはいけません。

- ESRCHは対象のプロセスが存在しないことを表します。確かめてから送るまでの間に終了した場合などなので、既に終了していたと扱って構いません。
- EPERMのような他の失敗は、権限が無いなど、対象が終了したとは限らない失敗です。エラーデータを含めて警告やログに残します。
  対象はまだ動いているかもしれないので、PIDファイルは消さずに残します。

シェルの`kill`は、どちらの失敗でも同じ終了コードを返します。
シェルでは`kill`のエラーメッセージを捨てずにログに残して、後で原因を区別できるようにしてください。

## 例

Node.jsで書いた例です。
他の言語でも同じ形になります。

起動されたプロセスの側です。

```typescript
import { rm, writeFile } from "node:fs/promises";
import process from "node:process";

// 動き始めたらPIDファイルを置きます。
async function start(pidPath: string): Promise<void> {
  await writeFile(pidPath, String(process.pid));
  // ...
}

// 自分から終了するときは、終了する前にPIDファイルを消します。
async function giveUp(pidPath: string): Promise<never> {
  await rm(pidPath, { force: true });
  process.exit(1);
}
```

シグナルを送る側です。
`pid`は起動したときに保存しておいたPIDです。

```typescript
import { readFile, rm } from "node:fs/promises";
import process from "node:process";

function hasErrorCode(err: unknown, code: string): boolean {
  return err instanceof Error && "code" in err && err.code === code;
}

async function stop(pid: number, pidPath: string): Promise<void> {
  let runningPid: number;
  try {
    runningPid = Number.parseInt(await readFile(pidPath, "utf8"), 10);
  } catch (err) {
    if (hasErrorCode(err, "ENOENT")) {
      console.info(`${pid}は既に終了していました`);
      return;
    }
    throw err;
  }
  if (runningPid !== pid) {
    console.warn(`PIDファイルの中身が${pid}ではなく${runningPid}なので、シグナルを送りません`);
    return;
  }
  try {
    process.kill(pid, "SIGTERM");
  } catch (err) {
    if (!hasErrorCode(err, "ESRCH")) {
      // 対象はまだ動いているかもしれないので、PIDファイルは残します。
      console.warn(`${pid}を止められませんでした: ${String(err)}`);
      return;
    }
    console.info(`${pid}は既に終了していました`);
  }
  // SIGTERMの既定の動作で終了すると、対象は自分でPIDファイルを消せません。
  await rm(pidPath, { force: true });
}
```

## この確認で防げないこと

強制終了されたときのように、PIDファイルを消せずに終了することはあります。
PIDファイルを確かめてからシグナルを送るまでの間に、対象が終了してPIDが再利用されることもありえます。
この確認は取り違える機会を大きく減らしますが、無くすものではありません。
シグナルを送った側が後始末でPIDファイルを消して、古いPIDファイルを長く残さないようにしてください。
