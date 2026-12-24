---
name: replace-directory
description: When replacing a whole directory with new contents, build the new contents in a sibling directory and swap it in with an atomic primitive (`renameat2` with `RENAME_EXCHANGE`, `mv --exchange`, `renamex_np` with `RENAME_SWAP`, or renaming a symlink into place), and fall back to a backup-and-rename sequence only when none is available, without calling that fallback atomic. Before any recursive delete, confirm on every write path that the target is absent, empty, or carries your own marker. Use when writing code or scripts that regenerate, sync, deploy, or refresh an output directory as a whole, that delete a directory recursively before rewriting it, or that describe such a replacement as atomic.
user-invocable: false
---

# ディレクトリを丸ごと置き換える時は、アトミックに入れ替える手段を優先する

生成物やキャッシュや配備先のように、ディレクトリを丸ごと新しい内容へ置き換える時は、
新しい内容を別のディレクトリに全て用意してから、対象と入れ替えてください。
入れ替えには、アトミックに入れ替えられる手段を優先して使います。

既存の内容を消してから書き込むと、途中で失敗した時に古い内容も新しい内容も残りません。
既存の内容の上へ書き込むと、新しい内容には無いファイルが残って、古い内容と新しい内容が混ざります。
どちらの形でも、書き込みの最中に読んだ相手は中途半端な内容を見ます。

再帰的な削除を伴うので、頻度が低くても、間違えた時に利用者のデータを消します。
後の節の、自分の管理下かの確認も必ず行ってください。

## 新しい内容は対象と同じ親に用意する

新しい内容を用意するディレクトリは、対象と同じ親ディレクトリに、衝突しない名前で作ります。

`rename`は別のファイルシステムへは移せず、`EXDEV`で失敗するためです。
システムの一時ディレクトリは、対象とは別のファイルシステムにあることがあります。

対象のパスに接尾辞を付けて名前を作る時は、先に対象のパスを正規化します。
設定や引数で与えられたパスは、末尾に`/`が付いていることがあります。
付いたまま接尾辞を付けると、用意するディレクトリが対象の中に作られて、対象の退避が自分の中への移動になって失敗します。

取得や生成が全て終わるまで、対象には触れません。
用意の途中で失敗したら、用意していたディレクトリを消して、対象は前の内容のまま残します。

`mkdtemp`のように一時ディレクトリを作る関数は、所有者だけが読み書きできる権限で作ります。
入れ替えるとその権限が対象の権限になるので、他のユーザやグループから読ませる対象では、入れ替える前に権限を揃えてください。

## アトミックに入れ替える

通常の`rename`は、中身のあるディレクトリを上書きできず、`ENOTEMPTY`で失敗します。
対象が既にある時は、以下のどちらかの手段を使います。
対象がまだ無い時は、通常の`rename`で移すだけで足ります。

### 2つのディレクトリを交換する

Linuxでは、`renameat2`に`RENAME_EXCHANGE`を渡すと、2つのパスをアトミックに交換できます。
読み手から見て、対象が存在しない瞬間も、古い内容と新しい内容が混ざる瞬間もありません。

- 両方のパスが存在している必要があります。片方が無いと`ENOENT`で失敗します。
- 両方が同じファイルシステムにある必要があります。別のファイルシステムだと`EXDEV`で失敗します。
- ファイルシステムが交換に対応している必要があります。対応していないと`EINVAL`で失敗します。

コマンドでは、GNU coreutilsの`mv --exchange`か、util-linuxの`exch`が同じ交換を行います。

```console
mv --exchange --no-target-directory output.staging output
exch output.staging output
```

`mv`には`--no-target-directory`を必ず付けます。
付けないと、移動先がディレクトリの時に、その中にある同じ名前のパスと交換しようとするためです。
同じ名前が無ければ失敗しますが、あれば失敗せずにそれと入れ替わります。
その後で古い内容のつもりで消すディレクトリは、対象の中にあった別のものになります。

プログラムからは、言語の標準ライブラリに交換の関数が無いことが多いので、以下のように呼びます。

- Rustでは、`rustix`の`renameat_with`に`RenameFlags::EXCHANGE`を渡すか、`nix`の`renameat2`に`RenameFlags::RENAME_EXCHANGE`を渡します。
- Goでは、`golang.org/x/sys/unix`の`Renameat2`に`RENAME_EXCHANGE`を渡します。
- Pythonの`os`、Node.jsの`fs`、.NETの`System.IO`には見当たらないので、libcの`renameat2`を外部関数として呼びます。

macOSでは、manページによると、`renamex_np`と`renameatx_np`に`RENAME_SWAP`を渡すと同じ交換になります。
ファイルシステムが対応していないと`ENOTSUP`で失敗します。

交換が済むと、古い内容は用意していた側の名前に移っています。
古い内容はそのディレクトリを消して捨てます。
この時点で置き換えは済んでいるので、削除に失敗しても警告に留めて、全体は成功として扱います。
失敗と報告すると、置き換えのやり直しが必要に見えるためです。

ファイルシステムが対応していないなどの理由で交換に失敗した時は、後の節の退避してから入れ替える手順へ切り替えます。

### シンボリックリンクを張り替える

対象の名前をシンボリックリンクにしてよい場合は、内容ごとに別のディレクトリを作り、リンクが指す先を切り替える形にできます。
新しい内容を指すリンクを別の名前で作ってから、`rename`で対象の名前へ移します。
`rename`は既存のリンクをアトミックに置き換えるので、読み手は古い内容か新しい内容のどちらかを見ます。
これはPOSIXの`rename`の話です。
Windowsでも同じ形で置き換えられるとは限らないので、使う前に実機で確かめてください。

```console
ln --symbolic releases/new current.staging
mv --no-target-directory current.staging current
```

- `mv`には`--no-target-directory`を付けます。
  付けないと、リンクが指すディレクトリの中へ新しいリンクを移してしまいます。
- `ln --symbolic --force --no-dereference`で直接張り替えません。
  既存のリンクをどう置き換えるかは`ln`の実装に任されていて、消してから作る実装では、リンクが無い瞬間ができるためです。
- 古い内容のディレクトリは、張り替える前に開いた読み手がまだ読んでいることがあります。
  すぐに消すと困る読み手がいるなら、何世代か残してから消します。

既にディレクトリの実体がある名前は、通常の`rename`ではリンクへ置き換えられません。
前の節の交換は、ディレクトリとリンクのように種類の違うパス同士も入れ替えます。
交換が使えるなら、新しい内容を指すリンクを別の名前で作ってから、実体のディレクトリと交換すれば、途切れなくリンクの形へ移れます。
交換が使えない環境では、この形は最初から対象をリンクとして作れる場合に選びます。

## アトミックな手段が使えない時は、退避してから入れ替える

交換に対応していないファイルシステムや、Windowsのように既存のディレクトリを`MoveFileEx`で置き換えられない環境では、以下の順に移します。

- 既存の対象を、同じ親の中の退避の名前へ移します。
- 用意したディレクトリを、対象の名前へ移します。
- 退避を再帰的に消します。

この手順が保証するのは、古い内容と新しい内容が混ざらないことと、失敗した時に前の内容へ戻せることまでです。
アトミックではないので、関数名やコメントやドキュメントでアトミックと呼ばないでください。
読む人が、成り立たない保証を当てにするためです。

- 既存を退避してから用意したものを移すまでの間は、対象が存在しません。
  その瞬間に読んだ相手には、対象が無いように見えます。
  途切れなく見せる必要があるなら、シンボリックリンクを張り替える形にします。
- その間にプロセスが落ちると、対象が無いまま、退避と用意したディレクトリが残ります。
  備えるなら、次の起動の時に退避の残りを見つけて対象の名前へ戻し、用意したディレクトリを消します。
  用意の途中で落ちた時も、用意していたディレクトリが残ります。
  備えないなら、落ちた時は手で戻す必要があることを書いておきます。
- 用意したものを移すのに失敗したら、退避を対象の名前へ戻してから、失敗を伝えます。
- 用意したものを移した後の、退避の削除の失敗は、警告に留めます。
  置き換えは済んでいるためです。
- 後始末が失敗しても、元の失敗を消さないでください。
  `finally`の中の後始末が例外を投げると、本来伝えるべき失敗が後始末の失敗に置き換わります。
- 同時に2つの置き換えが走ると、退避と移動が互いに割り込んで壊れます。
  ロックで1つずつにするか、同時には実行しない前提であることを書いておきます。

Node.jsで書いた例です。
他の言語でも同じ形になります。

```typescript
import { access, chmod, mkdtemp, rename, rm } from "node:fs/promises";
import path from "node:path";

function hasErrorCode(err: unknown, code: string): boolean {
  return err instanceof Error && "code" in err && err.code === code;
}

async function moveIntoPlace(staging: string, target: string): Promise<void> {
  const backup = `${staging}.backup`;
  const hadTarget = await rename(target, backup).then(
    () => true,
    (err: unknown) => {
      if (hasErrorCode(err, "ENOENT")) {
        return false;
      }
      throw err;
    },
  );
  try {
    await rename(staging, target);
  } catch (err) {
    if (hadTarget) {
      // 前の内容へ戻してから失敗を伝えます。戻せなかった時は両方の失敗を伝えます。
      await rename(backup, target).catch((restoreErr: unknown) => {
        throw new AggregateError([err, restoreErr], `${target}を${backup}から戻せませんでした`);
      });
    }
    throw err;
  }
  // ここで置き換えは済んでいるので、退避の削除の失敗は警告に留めます。
  await rm(backup, { recursive: true, force: true }).catch((err: unknown) => {
    console.warn(`${backup}を消せませんでした: ${String(err)}`);
  });
}

// この例は以下を扱いません。写して使う時は、この前提も一緒に残します。
// - 退避してから移すまでの間に落ちると、対象が無いまま、
//   `.backup`で終わる名前の退避と、用意したディレクトリが残ります。
//   次の起動で戻す処理は無いので、手で退避を対象の名前へ戻し、用意したディレクトリを消します。
// - 用意の途中で落ちると、対象は元のまま、対象の名前に`.staging-`と乱数が続く名前の、用意したディレクトリだけが残るので、手で消します。
// - ロックしないので、同じ対象の置き換えを同時には実行しません。
// - 確認してから消すまでの間に対象が差し替えられる競合は防ぎません。
// - 対象がシンボリックリンクだと、リンクが実体のディレクトリに置き換わり、リンク先の古い内容は残ります。
async function replaceDirectory(
  target: string,
  marker: string,
  mode: number,
  build: (staging: string) => Promise<void>,
): Promise<void> {
  // 末尾の`/`を取り除きます。付いたままだと、用意するディレクトリが対象の中に作られます。
  const resolved = path.resolve(target);
  await assertReplaceable(resolved, marker);
  // 用意するディレクトリは対象と同じ親に作ります。
  const staging = await mkdtemp(`${resolved}.staging-`);
  try {
    await build(staging);
    // 目印の無い内容へ置き換えると、次の置き換えが管理下と認めずに止まります。
    await access(path.join(staging, marker)).catch((err: unknown) => {
      throw new Error(`新しい内容に${marker}が無いので、置き換えません`, { cause: err });
    });
    // `mkdtemp`は所有者だけが読み書きできる権限で作るので、対象に付ける権限へ揃えます。
    await chmod(staging, mode);
    await moveIntoPlace(staging, resolved);
  } catch (err) {
    // 後始末の失敗で元の失敗を消しません。
    await rm(staging, { recursive: true, force: true }).catch((cleanupErr: unknown) => {
      console.warn(`${staging}を消せませんでした: ${String(cleanupErr)}`);
    });
    throw err;
  }
}
```

## 再帰的に消す前に、自分の管理下かを確かめる

どの手段で入れ替えても、最後に古い内容を再帰的に消します。
対象のパスは設定や引数で与えられることが多く、指定を誤ると無関係なディレクトリを中身ごと消します。

書き込む前に、対象が以下のどれかであることを確かめて、どれでもなければ何も変えずに止まります。

- まだ存在しない。
- 空のディレクトリである。
- 自分が書いた目印のファイルを持っている。

```typescript
import { readdir } from "node:fs/promises";

async function assertReplaceable(target: string, marker: string): Promise<void> {
  const entries = await readdir(target).catch((err: unknown): string[] => {
    if (hasErrorCode(err, "ENOENT")) {
      return [];
    }
    throw err;
  });
  if (0 < entries.length && !entries.includes(marker)) {
    throw new Error(`${target}には${marker}が無いので、置き換えません`);
  }
}
```

新しい内容にも、同じ目印を入れておきます。
目印の無い内容へ置き換えると、その置き換えは通りますが、次の置き換えからは目印が無いとして止まり続けます。
入れ替える前に、用意したディレクトリが目印を持つことを確かめてください。

この確認は、丸ごとの置き換えだけでなく、そのディレクトリへ書き込む全ての経路に掛けます。
一部だけを書き換える経路が、確認をせずに無関係なディレクトリへ目印を書くと、
次の丸ごとの置き換えがそこを自分の管理下とみなして、中身ごと消すためです。
一部だけを書き換える経路の確認は過剰に見えて外されやすいので、この理由をコメントに残してください。

目印は、名前があるかを見るだけでは、同じ名前のファイルを持つ無関係なディレクトリを通します。
`index.json`のようなありふれた名前を目印にする時は、中身を自分の形式で読めることまで確かめます。

確認してから消すまでの間に対象が差し替えられる競合と、対象がシンボリックリンクである場合は、この確認では防げません。
扱わないなら、扱わない前提をコメントに書いておきます。

## 一部だけの更新は同じ保証にならない

ディレクトリの中の一部のファイルだけを書き換える更新は、丸ごとの置き換えと同じ保証になりません。
ファイルごとに別の名前で書いてから`rename`で置き換えても、アトミックになるのは1つずつのファイルだけです。
途中で落ちると、新しいファイルと、古い索引や古い他のファイルが並んだ状態が残ります。

丸ごとの置き換えと一部だけの更新を、同じ言葉で説明しないでください。
全体として揃っていることが要るなら、一部だけの更新でも、変わらないファイルを含めた一式を用意して丸ごと入れ替えます。
