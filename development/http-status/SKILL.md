---
name: http-status
description: When branching on an HTTP response status, classify only the expected successes and the known failures, and treat every other status as unknown instead of folding it into a negated condition such as "not 401". Report unknown statuses with the status code. Use when writing or reviewing code that branches on an HTTP response status.
user-invocable: false
---

# HTTPのステータスは期待するものだけを判定する

HTTPのステータスで分岐するときは、
期待する成功と既知の失敗だけを判定して、
それ以外は判定できないものとして扱ってください。
「401以外」のような否定の条件に、想定していないステータスを含めないでください。

5xxや想定していない4xxは、判定したい性質についての情報を持ちません。
そうした応答を既知の場合のどちらかに寄せると、
障害の時に誤った判断をしたまま気付けなくなります。

例えば、匿名で読めるかどうかを確かめるときは、次の3つに分けます。

- 2xx: 認証なしで読める
- 401: 認証が要る
- それ以外: 判定できないので、ステータスを添えて警告する

```text
// 避ける
if (status == 401) { 認証が要る }
else { 認証なしで読める }

// 使う
if (200 <= status && status < 300) { 認証なしで読める }
else if (status == 401) { 認証が要る }
else { 判定できないので、ステータスを添えて警告する }
```

避ける方の書き方では、
サーバが再起動中で503を返したときも、認証なしで読めると判定して黙って続けてしまいます。
確かめるのが一度だけなら、
サーバが復旧した後も認証情報を持たないままになり、読めるはずのものが読めなくなります。

## 既知の失敗の決め方

既知の失敗に何を入れるかは、判定したい性質で決めます。
例えば存在を確かめるときの404は、存在しないことを表す既知の失敗です。
一方で匿名で読めるかどうかを確かめるときの404は、
認証が要るかどうかについての情報を持たないので、判定できないものとして扱います。

## 判定できないときの扱い

判定できないときにどう続けるかは、既知の場合とは別に決めてください。
続けるなら、受け取ったステータスを添えて警告を出します。
続けられないなら、ステータスを添えたエラーにします。

5xxや429のような一時的な失敗が想定される取得は、
判定の前に再試行するのも有効です。
再試行しても期待する成功か既知の失敗にならなければ、判定できないものとして扱います。
