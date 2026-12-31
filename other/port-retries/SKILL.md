---
name: port-retries
description: Port HTTP and RPC retry logic to Go - which failures are retried, exponential backoff, jitter, Retry-After, deadlines, retry budgets and one idempotency key per operation. Use when porting an API client or SDK, or any code that calls a service more than once on failure.
---

# Port Retries (Budgets, Backoff and Idempotency)

Go's `net/http` client does not retry a 503 and does not know `Retry-After`. The original often does, inside a library nobody remembers: urllib3's `Retry`, `axios-retry`, an SDK's default of two attempts. A port without it fails more often; a port with too much of it turns a slow dependency into a dead one.

## When to use

- Porting an API client, an SDK or a job that calls a payment, mail or model service.
- Replacing a retry decorator, an interceptor or a library default with Go code.
- The dependency saw double charges, or a traffic peak that grew while it was already failing.

## Inspect the original

- Find every layer that retries: the library, the wrapper, the job, the load balancer. Three layers of three attempts are 27 calls.
- List what is retried: which statuses, which network errors, which methods. Is a POST retried?
- Write down the schedule: first delay, factor, cap, jitter, the limit on attempts and on total time.
- Read how `Retry-After` is used (seconds or an HTTP date), and what happens when it is longer than the time left.
- Find where the idempotency key is made. Inside the loop it protects nothing.

## Go traps and fixes

1. **Sleeping without a way out.** `time.Sleep` ignores cancellation. Wait in a `select`, and give up at once when the wait would pass the deadline: the last answer is worth more than a timeout.
2. **Leaking the failed response.** A body that is neither read nor closed keeps its connection. Drain a little of it, close it, then wait.
3. **Sending an empty body the second time.** The first attempt consumed the reader. Build the request inside `try`, or call `req.GetBody`.

```go
// RetryPolicy: Attempts counts the first call too, and the delay doubles from Base up to Max.
type RetryPolicy struct {
	Attempts  int
	Base, Max time.Duration
	Jitter    func(time.Duration) time.Duration
}

// Do calls try until the answer is final, and returns the last answer as it is.
func (p RetryPolicy) Do(ctx context.Context, try func(context.Context) (*http.Response, error)) (*http.Response, error) {
	for attempt, delay := 1, p.Base; ; attempt, delay = attempt+1, min(delay*2, p.Max) {
		resp, err := try(ctx)
		final := err == nil && resp.StatusCode != http.StatusTooManyRequests && resp.StatusCode < 500
		if final || attempt >= p.Attempts || ctx.Err() != nil {
			return resp, err
		}
		wait := p.Jitter(delay)
		if err == nil {
			wait = retryAfter(resp.Header.Get("Retry-After"), time.Now(), wait)
		}
		if end, ok := ctx.Deadline(); ok && time.Until(end) <= wait {
			return resp, err // no time for another try: hand back what we have
		}
		if err == nil {
			_, _ = io.CopyN(io.Discard, resp.Body, 64<<10)
			_ = resp.Body.Close()
		}
		select {
		case <-ctx.Done():
			return nil, ctx.Err()
		case <-time.After(wait):
		}
	}
}

// retryAfter reads both forms of the header, seconds and an HTTP date, or gives otherwise.
func retryAfter(value string, now time.Time, otherwise time.Duration) time.Duration {
	if secs, err := strconv.ParseUint(value, 10, 31); err == nil {
		return time.Duration(secs) * time.Second
	}
	if at, err := http.ParseTime(value); err == nil {
		return max(at.Sub(now), 0)
	}
	return otherwise
}
```

4. **A new idempotency key per attempt.** Make one key per operation, before the first attempt, and store it with the job if the job itself can run again.
5. **No budget.** When a dependency is down, every caller sends its full number of attempts. Let the calls pay for the retries, so that an outage makes the load 1.1 times as large and not 3 times. Count in whole calls: ten times `0.1` is not `1`.

```go
// RetryBudget allows one retry for every Per calls, and saves up at most Max of them.
type RetryBudget struct {
	Per, Max int
	mu       sync.Mutex
	calls    int
}

// Allow is asked before each send. A first call always goes out and pays towards a retry.
func (b *RetryBudget) Allow(retry bool) bool {
	b.mu.Lock()
	defer b.mu.Unlock()
	if !retry {
		b.calls = min(b.calls+1, b.Per*b.Max)
		return true
	}
	if b.calls < b.Per {
		return false
	}
	b.calls -= b.Per
	return true
}
```

## Prove it with go-anything

```sh
go-anything app client-check retry > plan.json     # statuses, Retry-After, a cap and a deadline
go-anything app client-check retry --original original.json --candidate go.json
go-anything security init replay_protection
go-anything app record . --effects http --effect-response "POST /charge=503" --inputs jobs.jsonl -- python3 worker.py
go-anything app replay . --build ./go/app/app
```

Run the plan on a fake clock (`testing/synctest`), so three seconds of backoff take no time. The recorded effects count every call that left the process.

## Checklist

- [ ] The same failures are retried as in the original, and nothing else; a 400 is sent once.
- [ ] Attempts and delays match on a fake clock, with jitter switched off for the comparison.
- [ ] `Retry-After` works as seconds and as a date, and a wait past the deadline ends the call at once.
- [ ] All attempts of one operation carry the same idempotency key and the full body.
- [ ] Only one layer retries, and it has a budget.

## Does not cover

- Stopping work when the caller leaves: see [port-cancellation](../port-cancellation/SKILL.md).
- Redelivery from a queue: see [port-queue-worker](../port-queue-worker/SKILL.md).
