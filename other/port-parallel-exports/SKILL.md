---
name: port-parallel-exports
description: Port code that renders, converts or exports many files at once to Go - result order, limits, repeatable output, temporary files and cancelled runs. Use when migrating a batch exporter, build step, image pipeline or a Promise.all / ThreadPoolExecutor job to goroutines.
---

# Port Parallel Exports (Order, Limits, Determinism, Temp Files, Cancel)

Starting a goroutine per file is one word. The rest of the original is what makes an export dependable: results in the order of the input, no more jobs than the machine holds, the same bytes on each run, and no half file with a good name after Ctrl-C.

## When to use

- Porting `Promise.all`, `p-limit`, `ThreadPoolExecutor.map`, `make -j` style steps or a render farm's worker.
- The result list or an archive has another order on each run.
- After a cancelled run the next one takes a broken file for a finished one.

## Inspect the original

- Find the order of the results: the input's (`Promise.all`, `executor.map`) or the order they finish in (`as_completed`)?
- Find which error the user sees when two jobs fail, and whether the others are stopped, finished or left running.
- Find the limit and where it comes from: a number, the processor count, memory? Do the tools it starts use many threads themselves?
- Find what makes two runs differ: dates in the output, random names, the order of a folder listing, compression with several threads.
- Find where temporary files go, what they are called when two jobs export the same name, and who deletes them.

## Go traps and fixes

1. **Appending results as they finish.** A mutex makes it safe and leaves the order to chance. Give each job its place in a slice that was made before.
2. **Reporting the error that came first.** After the first failure cancels the others, they fail too, with `context.Canceled`, and may win the race. Report the failure with the lowest index that is not caused by the cancel.
3. **A goroutine for each job with the limit inside it.** With a hundred thousand jobs all of them exist at once. Take the place before starting the goroutine.

```go
func exportAll[T any](ctx context.Context, limit int, jobs []string, run func(context.Context, string) (T, error)) ([]T, error) {
	ctx, cancel := context.WithCancel(ctx)
	defer cancel()
	results, errs := make([]T, len(jobs)), make([]error, len(jobs))
	places := make(chan struct{}, max(limit, 1))
	var wg sync.WaitGroup
	for i, job := range jobs {
		places <- struct{}{} // wait for a place before the goroutine exists
		if err := ctx.Err(); err != nil {
			errs[i] = err
			break
		}
		wg.Add(1)
		go func() {
			defer func() { <-places; wg.Done() }()
			if results[i], errs[i] = run(ctx, job); errs[i] != nil {
				cancel()
			}
		}()
	}
	wg.Wait()
	var stopped error
	for i, err := range errs {
		if err != nil && !errors.Is(err, context.Canceled) {
			return nil, fmt.Errorf("%s: %w", jobs[i], err)
		}
		stopped = cmp.Or(stopped, err)
	}
	if stopped != nil {
		return nil, stopped
	}
	return results, nil
}
```

4. **Writing straight to the final name.** A cancelled run leaves half a file that looks finished. Write to a new temporary file in the same folder, and rename it only after everything went well.

```go
func writeExport(target string, produce func(io.Writer) error) error {
	tmp, err := os.CreateTemp(filepath.Dir(target), ".export-*")
	if err != nil {
		return err
	}
	err = errors.Join(produce(tmp), tmp.Close())
	if err == nil {
		err = os.Rename(tmp.Name(), target)
	}
	if err != nil {
		_ = os.Remove(tmp.Name())
	}
	return err
}
```

`CreateTemp` makes the file private (0600): set the original's mode before the rename.

5. **`runtime.NumCPU()` in a container.** It ignores the container's CPU quota. `runtime.GOMAXPROCS(0)` follows the quota on Linux from Go 1.25 on. Divide by the threads each external tool starts.
6. **Output that depends on the run.** Maps, `time.Now()` and file times in archives give other bytes each time. Sort the keys, and set a fixed time where the original does. Add floats in input order, not as jobs finish: the sum depends on it.

## Prove it with go-anything

```sh
go-anything app record --fresh assets --normalize timestamps --inputs exports.jsonl . -- node export.js
go-anything app replay . --build ./go/app/app
go-anything record ./go/export-go --inputs jobs.jsonl
go-anything gate ./go/export-go
go test -race -count=20 ./...
```

`app record` runs each case twice and turns what differs into a wildcard. Read those lines: an order that varies in the original is a decision for you, not for the port.

## Checklist

- [ ] Limits of 1, 2 and 16 give the same bytes and the same order.
- [ ] Ctrl-C at any moment leaves only complete files, and no temporary ones.
- [ ] With two failing jobs the message names the same one on each run.
- [ ] Two jobs with the same output name do what the original does.
- [ ] Memory stays flat when the list of jobs grows ten times.

## Does not cover

- Races and leaked goroutines: see [verify-concurrency](../verify-concurrency/SKILL.md).
- Shared frames between workers: see [verify-buffer-reuse](../verify-buffer-reuse/SKILL.md).
