---
description: Use to evaluate Phel code and see what it returns, without writing a test.
argument-hint: "<phel expression>"
allowed-tools: "shell(vendor/bin/phel *)"
---

# Evaluate Phel

One expression:

```bash
vendor/bin/phel eval '(+ 1 2)'
```

Several forms, or anything that needs the library:

```bash
vendor/bin/phel eval - <<'PHEL'
(ns scratch.check (:require phel.pdo :as pdo))
(println (pdo/quote (pdo/connect "sqlite::memory:") "I'm fine."))
PHEL
```

Report the result. On an error, name the layer: Phel, interop or database.
