---
name: fleece
license: MIT
description: >-
  Fleece 0.10.0 JSON mapping for F# on System.Text.Json (Fleece.SystemTextJson). Use when F# code builds or reads JSON by hand (JsonNode, JsonElement, GetProperty, Utf8JsonWriter, boxed (string * obj) lists) and could map it with ToJson/OfJson or codecs instead; when code uses jobj, .=, .@, jreq, jopt, codec { } or ofObjCodec; or when such code fails with FS0071 "default type 'IEncoding'" or long "No overloads match for method 'GetCodec'" errors.
metadata:
  package: "Fleece.SystemTextJson"
  package-version: "0.10.0"
  fsharpplus-version: "1.9.1"
  upstream-repo: "fsprojects/Fleece"
  dotnet-sdk: "10.0.404"
---

Fleece maps F# values to and from JSON, after Haskell's Aeson: a type says how it encodes (`ToJson`) and decodes (`OfJson`), or gives one codec for both (`get_Codec`). It is built on FSharpPlus and resolves codecs by SRTP at compile time. 0.10.0 (May 2022) is the last stable release; it works with FSharpPlus 1.9.1.

## Route the task

| Task | Read |
|---|---|
| Write JSON from F# values: `jobj`, `.=`, `.=?`, `toJson`, `toJsonText`, indented output, streaming a large array | `references/encoding-and-decoding.md` |
| Read JSON into F# values: `OfJson`, `.@`, `.@?`, `ofJsonText`, `ofJsonValue`, `ParseResult`, `DecodeError` | `references/encoding-and-decoding.md` |
| One definition for both directions: `codec { }`, `jreq`, `jopt`, `ofObjCodec`, unions, explicit `...With` codecs | `references/codecs.md` |
| Slow builds, FS0071 or "No overloads match for method 'GetCodec'", errors that stop at the first field, outdated docs | `references/pitfalls.md` |

## Non-negotiable rules

1. Compile every Fleece change before presenting it; codecs resolve at compile time, so a mistake shows only as a build error.
2. `open Fleece` and `open Fleece.SystemTextJson`. Do not `open FSharpPlus` in a file that defines codecs or `ToJson`/`OfJson`: F#+'s generic `<!>` and `<*>` then take over Fleece's narrower ones, and on net7.0 and later builds get 2–4× slower (fsprojects/Fleece#146). Where another guide says to open FSharpPlus wherever it removes ceremony, this rule wins in those files.
3. Annotate what is decoded and what is built: `let p: ParseResult<Person> = ofJsonText text`, `let e: Encoding = jobj [ ... ]`, `(ofJsonText text: ParseResult<Encoding>)`. An open type defaults to `IEncoding`, which has no codec, and the error lists every overload.
4. `codec { ... and! ... }`, `<*>` and `monad` keep only the first decoding error. To report every problem at once, combine with F#+'s zip applicative `<.>`, or merge errors with `++`, which gives `Multiple [...]` (see `references/encoding-and-decoding.md`).
5. Fleece builds an `Encoding` tree in memory. For output too large to hold, keep a streaming `Utf8JsonWriter` and write each element with `writer.WriteRawValue (toJsonText x)`.
6. Most upstream docs target System.Json and 0.9; trust this skill and a build against the installed package over them (see `references/pitfalls.md`).

Every example in `references/` runs on its own from `#r "nuget: ..."` and ends with the output it prints. After upgrading Fleece, FSharpPlus or the SDK, run `dotnet fsi scripts/check_examples.fsx references/*.md` from this folder to check them all again. The examples were written for this skill; the API they describe is Fleece's (Apache-2.0).
