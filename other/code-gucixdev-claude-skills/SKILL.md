---
name: code
description: Everything about doing the work - short answers and cheap reads (search before whole files), how code is written (his C manifest, data-oriented design, language choice, YAGNI ladder), and proving it works (real run before done, tests, benchmarks, Lean 4 for optimized C). Applies to every reply, read, code or config change and every done.
metadata:
  priority: "0"
  tags: "#dev #c #c89 #dod #performance #memory #bash #emacs #rust #go #mojo #architecture #code #python #perl #elisp #lisp #typescript #ruby #rails #thirdparties #ponytail #minmax #8020 #yagni #thinking #debugging #investigation #saas #crud #sqlite #business #webdev #leanctx #context #tokens #reading #caveman #output #chat #verify #testing #done #proof #quality #fuzzing #coverage #bench #measurement #lean4 #formal #verification #optimization #domain-code"
  requires: "?cmd:tmux ?cmd:bats ?cmd:inotifywait ?cmd:clang ?cmd:gcov ?cmd:hyperfine ?cmd:perf ?cmd:gdb ?cmd:strace ?cmd:valgrind ?cmd:coredumpctl ?cmd:lake cmd:gcc ?cmd:elan"
---

# code

Say less, read less, write less, prove it. The digest applies always; the parts have the detail.

## Always

- Answer first, without ceremony, with the exact payload (paths, commands, numbers), short words, one idea per
  sentence. Text that stays in a file is not chat: `conventions (docs)`.
- Read by intent: search before whole files, an outline before a range, the diff after an edit; batch independent
  lookups in one turn; never re-read what is already in context; point at code by path and line (`code (reading)`).
- Big output goes to a file, then grep, count, head - only the decisive lines come back (`code (output)`). Waiting,
  deferred tools and web reads: `code (tools)`. Count before reading, quiet flags, a repeated lookup becomes a
  script: `code (budget)`.
- Write less: does it need to exist, is it installed, is it one line (`code (ponytail)`). Unknown cause: investigate
  from evidence before a fix (`code (thinking)`).
- Done means shown: run the real test, read the log or exit state, drive the TUI, see the output; then stop
  (`code (done)`). Faster means measured (`code (bench)`); equal means proved or exhaustively tested
  (`code (lean4)`).

<!-- digest -->

## Parts

Read the part when the task matches. What each one holds, at length: `references/parts.md`.

### Say less, read less

- [caveman](references/caveman.md) - how to talk in chat; every reply.
- [reading](references/reading.md) - any file read or search.
- [output](references/output.md) - a command or tool result with much output.
- [tools](references/tools.md) - loading deferred tools, waiting on jobs, web reads.
- [budget](references/budget.md) - a long or expensive session.
- [compress](references/compress.md) - only a prose file he names to be cut.
- [review](references/review.md) - only PR comments he wants to paste.

### Write code

- [ponytail](references/ponytail.md) - every code or config change, a review, an audit, "what was simplified".
- [languages](references/languages.md) - picking or writing a language, data structures, performance.
- [saas](references/saas.md) - an app with users, records and payments.
- [thinking](references/thinking.md) - choosing an approach, a bug with unknown cause, stuck.

### Prove it

- [lean4](references/lean4.md) - any Lean or formal proof task, dowód, weryfikacja formalna.
- [debug](references/debug.md) - a crash, hang, leak, misbehaviour or slowdown.
- [bench](references/bench.md) - before claiming anything is faster or smaller, and when optimizing.
- [test](references/test.md) - writing or running tests, fuzzing, coverage, CI.
- [done](references/done.md) - before every "done", and when checking finished work.
