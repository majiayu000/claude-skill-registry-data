---
name: node-typescript-direct-run
description: Write code that Node.js runs directly without a build step in TypeScript with Node.js type stripping, not in JavaScript (.js/.mjs). Covers GitHub Actions JavaScript actions, files imported from actions/github-script, and scripts passed to node, including file extensions, imports, tsconfig.json, and runtime dependencies. Use when writing or reviewing such code, or choosing its file extension.
user-invocable: false
---

# Node.jsで直接実行するコードもTypeScriptで書く

ビルドせずにNode.jsで直接実行するコードも、JavaScriptではなくTypeScriptで書いてください。
Node.jsは型の除去(type stripping)でTypeScriptのファイルをそのまま実行できるので、
ビルドの手間を避けるために`.js`や`.mjs`で書く理由はありません。
Node.jsは型を検査しませんが、
エディタやCIの`tsc`で型を検査できるだけでもJavaScriptより安全です。

対象は以下です。

- GitHub ActionsのJavaScript action。
  `action.yml`の`main`、`pre`、`post`に`.ts`のファイルをそのまま指定します。
- `actions/github-script`の`script`からimportするファイル。
- `node`に直接渡して実行するスクリプト。

```yaml
# Node.jsは型を取り除いてそのまま実行するので、ビルドせずに指定します。
runs:
  using: node24
  main: index.ts
```

## 拡張子とモジュールの種類

`.ts`のファイルがESMとCommonJSのどちらとして読まれるかは、
`.js`と同じく最も近い`package.json`の`type`で決まります。

- `tsc`やESLintを開発時の依存に入れる`package.json`があるなら、
  そこに`"type": "module"`を書いて、拡張子は`.ts`にします。
  JavaScript actionはリポジトリごと取得されるので、
  リポジトリのルートの`package.json`がサブディレクトリのアクションにも効きます。
- `package.json`を置かない時や、既存の`package.json`を`"type": "module"`にできない時は、`.mts`にします。
  配置先の親ディレクトリの`package.json`に左右されずにESMとして読まれます。
- `.mts`にする時は、入口だけでなく、importされるファイルも全て`.mts`にします。
  `.ts`のまま残したファイルは親ディレクトリの`package.json`次第でCommonJSとして読まれ、
  `does not provide an export named`のエラーでimportに失敗します。

## import

- 相対importには`.ts`(`.mts`)の拡張子をそのまま書きます。
  Node.jsは拡張子を補ったり書き換えたりしないので、
  拡張子を省略したimportも、`tsc`の出力を前提にした`.js`の拡張子のimportも解決できません。
- 型のimportには`type`を付けます。
  importする名前が全て型なら`import type`と書き、一部だけが型ならその名前に`type`を付けます。
  Node.jsはimportした名前が型かどうかを判断しないので、
  `type`が無いと値のimportとして扱い、実行時に`does not provide an export named`のエラーになります。

```typescript
// 避ける
import { greet, Greeting } from "./greet";

// 良い
import { greet, type Greeting } from "./greet.ts";
```

## tsconfig.json

Node.jsは`tsconfig.json`を読みません。
型の除去だけでは動かない書き方を、実行する前に`tsc`で検出するために以下を設定します。

```json
{
  "compilerOptions": {
    "noEmit": true,
    "module": "node20",
    "types": ["node"],
    "allowImportingTsExtensions": true,
    "erasableSyntaxOnly": true,
    "verbatimModuleSyntax": true
  }
}
```

- `module`を`node20`にして、
  `package.json`の`type`と拡張子からESMかCommonJSかを決めるNode.jsの規則で`tsc`に検査させます。
  `.mts`の入口から`.ts`のファイルをimportするような誤りも`tsc`が検出します。
  `nodenext`は今後のNode.jsに合わせて挙動が変わるので、挙動が確定している中で最新の値にします。
- `types`に`node`を書いて、開発時の依存に入れた`@types/node`の型を読み込みます。
  書かないと、`node:fs/promises`のような組み込みモジュールのimportを`tsc`が解決できません。
- `erasableSyntaxOnly`で、`enum`、実行時のコードを含む`namespace`、パラメータプロパティのような、
  型を取り除くだけでは動かない構文を禁止します。
  Node.jsはこれらを`ERR_UNSUPPORTED_TYPESCRIPT_SYNTAX`で拒否します。
- `verbatimModuleSyntax`で、型のimportに`type`を書くことを強制します。
- `allowImportingTsExtensions`で、`.ts`の拡張子を書いたimportを`tsc`が受け付けるようにします。
  `tsc`でJavaScriptも出力する構成では、
  代わりに`rewriteRelativeImportExtensions`で出力する時に拡張子を書き換えます。
- `paths`の別名はNode.jsが解決しないので使いません。

型の除去は型を検査しないので、`tsc`やESLintをCIで別に流して補います。

## JavaScript actionの実行時の依存

GitHub Actionsのランナーは、JavaScript actionのために`npm install`を実行せず、
`@actions/core`のようなライブラリも提供しません。
実行時の依存を使うには、依存ごとバンドルするか、`node_modules`をコミットする必要があります。
`node_modules`のコミットは、依存を更新するたびに中身を確かめられない大量の差分が入るので避けます。
バンドルせずに動かすなら、実行時の依存は持たないようにします。

- `node:fs/promises`のようなNode.jsの組み込みモジュールだけで書きます。
- `@actions/core`の機能をわずかしか使わないなら、
  ワークフローコマンドの出力や`INPUT_`で始まる環境変数の読み取りを自前で書きます。
- 外部のライブラリがどうしても必要なら、依存ごとバンドルしたファイルをビルドしてコミットします。
