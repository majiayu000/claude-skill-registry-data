---
name: fsharpplus
license: MIT
description: >-
  FSharpPlus (F#+) 1.9.1 style and API. Use in a project that references FSharpPlus, even if the user does not name it: when writing, reviewing or refactoring F#; when code uses generic `map`/`>>=`/`traverse`, the `monad`/`zapp` builders, transformers such as ReaderT, or lenses; or when that code fails with FS0071, FS0030 or 'No overloads match' errors.
metadata:
  package: "FSharpPlus"
  package-version: "1.9.1"
  upstream-repo: "fsprojects/FSharpPlus"
  upstream-commit: "d1643d2ac9346c6b2e6bf52765a0648177b5ed9e"
  dotnet-sdk: "8.0.425"
---

F#+ provides generic programming over F# types through statically resolved type parameters (SRTP). This skill targets FSharpPlus 1.9.1; its examples are verified with .NET SDK 8.0.425. For other versions, compile against the project's installed API.

## Route the task

| Symptom or task | Read |
|---|---|
| Need a generic function or operator, `tryParse`, `memoizeN`, collection helpers, `Map`/`Dict`/`Option` extension functions, transformer operations (`lift`, `get`, `throw`), or a check that a name exists | `references/generic-functions.md` |
| Ambiguous or missing function; wrong overload picked | `references/namespaces-and-shadowing.md` |
| FS0071, FS0030 (value restriction), FS0001, FS0073, "No overloads match" or "default type 'obj'" | `references/srtp-errors.md` |
| `monad` CE, applicative CE, or transformer stacks | `references/computation-expressions.md` |
| Make a custom type work with `map`, `bind`, or `traverse`; upstream design principles | `references/extending-types.md` |
| Style, its exceptions, ceremony and layout; refactoring to house style | `references/idioms-and-antipatterns.md` |
| Accumulate errors from independent checks (`Result`, `zapp`, `<.>`, `Validation`); domain containers, `NonEmptyList`, `DList` | `references/validation-and-custom-types.md` |
| Lenses, prisms, `view`/`setl`/`over`, lens operators; `State` `get`/`put` | `references/state-and-optics.md` |
| Optional or fallible workflows, config parsing, Kleisli `>=>` | `references/application-workflows.md` |
| Decoders/encoders, `ReaderT` codecs, `OptionT<Async>` routing | `references/codecs-and-composed-effects.md` |

## Non-negotiable rules

1. Compile F#+ code before presenting it; SRTP errors appear only at compile time. Finish only when the project builds with no errors and no new FS0064 warnings.
2. Open `FSharpPlus` in each F# file where its functions remove ceremony; add `FSharpPlus.Data` only for its types and `FSharpPlus.Lens` only for optics.
3. Once loaded, this style covers every F# file in the project, not only those opening FSharpPlus: generic `map`, `>>=`, `traverse` and `monad` even on known types; one spelling for each operation that has a generic F#+ form with the same semantics (`<|>`, not also `Option.orElse`); and no ceremony, such as a pipe inside parentheses (see `references/idioms-and-antipatterns.md`).
4. Style yields to semantics, inference, the repository's written rules, built-in `async`/`task` and other libraries' builders and operators, measured hot paths, and .NET interop. Semantics: Result accumulation needs `zapp`, `map2` or `(<.>)`, not `Result.map2`; on `list`, `<*>` is cartesian, `<.>` zips; keep `Int32.TryParse` where lenient `tryParse` would accept bad input.
5. When generic resolution fails, annotate the binding or the function's return type before trying anything else, leaving `_` holes for inference: `let items: _ list = monad.plus' { ... }`. A builder type argument such as `monad'<Task<_>>` is an alternative (see `references/computation-expressions.md`). Do not annotate `let!` patterns inside `monad`; that breaks inference in transformer stacks. Annotating the bound expression, as in `let! env = (ask: Stack<string>)`, is fine (see `references/srtp-errors.md`, case 6).
6. For F#+ names, trust `references/generic-functions.md` and the installed package. The online [API reference](https://fsprojects.github.io/FSharpPlus/reference/index.html) may describe a newer release, so a name it lists can still be missing from 1.9.1; the names-that-do-not-exist table in `references/generic-functions.md` and a build against the installed package decide.
