---
name: shadow-before-switch
description: Run a Go port beside the original on real calls before anyone depends on it - answer from the original, compare the port, sample, journal mismatches and turn them into cases. Use between a passing gate and enable or cut-over, for a unit, a server or a client of a paid API.
---

# Shadow Before the Switch

A recording holds the inputs you thought of. Real callers send the others. In a shadow run the original still answers every call, the port gets the same input on the side, and the only thing a mistake costs is a line in a log.

## When to use

- `gate` passes and the next step would be `enable`, `app wire` or a change at the load balancer.
- Real inputs cannot be copied into a recording, but the port may see them where they are.
- The port calls a model or an external API, where asking twice gives two answers.

## Inspect the original

- List every side effect of the unit: rows, mails, payments, files, cache entries. The port must not repeat them.
- Check how much time a caller has left: a comparison in the request path adds the port's time to every call.
- Check which data passes through and who may read a file that holds it.
- Decide the end now: how many compared calls, over which days, with which traffic (month end, a sale, a quiet Sunday).

## Go traps and fixes

1. **Doing the work twice.** A shadowed write writes twice. `shadow --side-effects` never calls the port for the exports you name, and `app shadow` with `--path-prefix` or `--sample-every` sends the build only GET, HEAD and OPTIONS. Without either flag it compares writes too: use a disposable database.
2. **Letting the comparison slow the caller down.** In a service of your own, hand the comparison to a bounded queue and drop when it is full. Count what you drop, or the report describes a quieter day than the one you had.
3. **Sampling calls at random.** Half of a session cannot explain a mismatch that needs all of it. Choose by a key, so a customer is compared always or never.

```go
// ShadowQueue takes comparisons off the request path. Submit never waits.
type ShadowQueue struct {
	jobs    chan func()
	Dropped atomic.Int64
}

func NewShadowQueue(depth int) *ShadowQueue {
	q := &ShadowQueue{jobs: make(chan func(), depth)}
	go func() {
		for job := range q.jobs {
			job()
		}
	}()
	return q
}

func (q *ShadowQueue) Submit(job func()) bool {
	select {
	case q.jobs <- job:
		return true
	default:
		q.Dropped.Add(1)
		return false
	}
}

// inSample picks the same keys in every process and after every restart.
func inSample(key string, percent uint32) bool {
	h := fnv.New32a()
	_, _ = io.WriteString(h, key)
	return h.Sum32()%100 < percent
}
```

4. **Reading "no mismatches" as success.** Zero mismatches out of zero compared calls is no evidence. Read `compared` first, then `matched`; `app shadow` exits 1 when it compared nothing.
5. **Keeping the journal.** `GO_ANYTHING_SHADOW_JOURNAL` writes the real arguments of every mismatching call. The file is private to its owner (mode 0600). Keep it off shared disks and out of version control, and delete it once its cases are recorded.

## Prove it with go-anything

One unit, called from Python or TypeScript:

```sh
go-anything shadow ./go/price-go --sample 0.1 --until 2027-03-31 --side-effects send_receipt
GO_ANYTHING_SHADOW_JOURNAL=/private/journal.jsonl python3 app.py
go-anything fuzz ./go/price-go --journal /private/journal.jsonl --keep   # mismatches become cases
```

A server, and a program whose dependencies must not be called twice:

```sh
go-anything app shadow . --build ./go/app/app --path-prefix /catalog --sample-every 20 --requests 1000 --keep
go-anything app record . --http --inputs go/app-cases/shadow/inputs.jsonl -- python3 server.py
go-anything app shadow-replay --inputs traces.jsonl --expected 200 --build "python3 -I adapter.py"
```

## Checklist

- [ ] The original answered every caller, also when the port failed, hung or was missing.
- [ ] No side effect ran twice, checked in the store and not only in the code.
- [ ] The number of compared calls and the days they cover meet the end you wrote down before.
- [ ] Every mismatch became a recorded case, or a difference the user accepted.
- [ ] Dropped and skipped comparisons are counted and reported next to the matches.
- [ ] The journal is deleted, and `GO_ANYTHING_UNIT_<NAME>=original` was tried once as the way back.

## Does not cover

- Proving that the port ran at all after the switch: see [verify-fallback](../verify-fallback/SKILL.md).
- The review and sign-off: see [review-migration](../review-migration/SKILL.md).
- Fixing what the shadow found: see [fix-mismatches](../fix-mismatches/SKILL.md).
