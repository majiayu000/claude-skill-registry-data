---
name: port-scheduled-jobs
description: Port cron jobs, billing schedules, recurring timers and calendar math to Go while handling IANA time zones, DST spring-forward gaps and fall-back repeated hours. Use when porting time-dependent or scheduled workflows.
---

# Port Scheduled Jobs (Time Zones and DST)

Clock math looks simple until daylight saving time (DST) shifts a day to 23 or 25 hours, a container ships without `/usr/share/zoneinfo`, or a month-end date rolls over. Pin the clock in `go-anything record` and test DST boundaries explicitly.

## When to use

- Porting cron schedulers, daily report triggers, invoice renewal calculators, or retry timers.
- Fixing 1-hour off-by-one bugs on DST transition days in `America/New_York` or `Europe/Berlin`.
- Eliminating flaky diffs caused by `time.Now()` or host-local time zones.

## Inspect the original

- Check which time zone rules the original uses: UTC, a named IANA zone (`America/New_York`), or the host's local zone.
- Check what happens for a scheduled wall-clock time that falls inside a DST spring-forward gap (e.g. `02:30` on spring-forward Sunday) or a fall-back repeated hour (`01:30` occurs twice).
- Check month-end semantics: does `Jan 31 + 1 month` clamp to `Feb 28/29` or overflow to `Mar 3`?
- Check whether overlapping job runs are skipped, queued, or allowed concurrently.

## Go traps and fixes

1. **`t.Add(24 * time.Hour)` shifts wall-clock time by 1 hour across DST.** Adding 24 elapsed hours across a 23-hour spring-forward day moves a `09:00` job to `10:00`. Use `t.AddDate(0, 0, 1)` in the target `*time.Location` for "same wall time tomorrow".
2. **Missing system tzdata in minimal containers.** Import `_ "time/tzdata"` so `time.LoadLocation` works even in `scratch` or distroless images.
3. **Spring-forward gap normalization.** Always check whether the constructed wall time preserves the intended local hour/minute, or clamp/advance to match the original's policy.

```go
func nextDailyRun(after time.Time, hour, minute int, loc *time.Location) time.Time {
	local := after.In(loc)
	y, m, d := local.Date()
	cand := time.Date(y, m, d, hour, minute, 0, 0, loc)
	if !cand.After(local) {
		// Next calendar day at the same local wall clock, surviving 23h/25h DST days.
		cand = time.Date(y, m, d+1, hour, minute, 0, 0, loc)
	}
	return cand
}
```

4. **Timers that cannot be stopped.** `time.Tick` gives no way to stop the ticker (before Go 1.23 it also leaked). Create `time.NewTicker` with `defer ticker.Stop()`, and exit cleanly on `ctx.Done()`.

```go
func runPeriodic(ctx context.Context, interval time.Duration, job func(context.Context)) {
	ticker := time.NewTicker(interval)
	defer ticker.Stop()
	for {
		select {
		case <-ctx.Done():
			return
		case <-ticker.C:
			job(ctx)
		}
	}
}
```

## Prove it with go-anything

Pin the clock when recording unit functions, and normalize timestamps when recording whole apps:

```sh
go-anything record ./go/sched-go --pin-clock --inputs dst-cases.jsonl
go-anything diff ./go/sched-go
go-anything app record --normalize timestamps . -- python3 scheduler.py
go-anything gate ./go/sched-go
```

## Checklist

- [ ] Every schedule uses an explicit `*time.Location` (never implicit `time.Local` unless the original does).
- [ ] `_ "time/tzdata"` is imported if the binary runs in minimal containers.
- [ ] Table tests cover normal days, DST spring-forward (23h day + gap time), DST fall-back (25h day + repeated time), and leap years.
- [ ] Daily/monthly schedules use calendar arithmetic matching the original's month-end rule, not `Add(24*time.Hour)`.
- [ ] Every `time.NewTicker` is stopped on cancellation (`defer ticker.Stop()`).

## Does not cover

- Concurrent worker pools and stale job cancellation: see [verify-concurrency](../verify-concurrency/SKILL.md).
- Queue retries, backoff, and offset commits: see [port-queue-worker](../port-queue-worker/SKILL.md).
