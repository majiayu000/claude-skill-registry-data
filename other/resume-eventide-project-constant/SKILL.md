---
name: resume
description: Bring back an item, a feature, an experiment, or content from any state but Open, Active, or Recorded. An alias of /item resume, /feature resume, /experiment resume, and /content resume.
argument-hint: "[<item> | <feature> | <experiment> | <content> | help]"
disable-model-invocation: true
---

The operator typed `/resume $ARGUMENTS`. `/resume` acts on an item, as `/item resume` does, or on a feature, an experiment, or content, as `/feature resume`, `/experiment resume`, and `/content resume` do.

1. Where the first word is `help`, print the text of `help.md` in the `item` skill's directory, beside this skill's, and do nothing more.
2. Where the words name an item, bring it back to Open or to Active, as the operator's words say. Where they do not say which, ask, as `/item resume` does. From the project root, run `slasher/system/foundation/load-rules.sh the-items-directory-holds-one-file-per-item`.
3. Where the words name a feature, an experiment, or content, bring it back to Active, as `/feature resume`, `/experiment resume`, or `/content resume` does. From the project root, run `slasher/system/foundation/load-rules.sh` with `an-implementation-runs-on-a-branch-to-a-declared-end`, then with `the-implementations-directory-holds-one-record-per-implementation`. Where it is content, run it with `content-is-an-implementation-without-the-steps-that-serve-only-code` too.
4. Where the record named cannot take the state, say so, name the state its kind takes instead, and do nothing more.
5. Where no words were typed, or the words do not say which record is meant, ask which, through the selection interface. Offer the items, features, experiments, and content that can take the state.
6. Where the project has no `slasher/` directory, run `system/foundation/load-rules.sh` in place of `slasher/system/foundation/load-rules.sh`. Follow each rule it prints, and the rules its triggers then name.
