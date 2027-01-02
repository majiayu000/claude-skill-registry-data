---
name: first-fastapi-worker
description: Compare FastAPI BackgroundTasks with a first background worker for reports and CSV or PDF downloads after restart. Covers approved payments, SQLite, PostgreSQL, Full Stack FastAPI Template, NiceGUI and long-running Streamlit tasks.
---

# Finish a FastAPI calculation after the server stops

**Lost a POST or GET reply, or got a 500?** Skip setup. Keep code, queue, journal and approval. [Restore disk access](https://github.com/primitivesystemsdev/examples/blob/dda84d396db470d98535420c7660cadd59888095/python/first_worker/app_jobs/README.md#check-a-saved-report-after-a-500) if needed. As the same owner, GET the original URL on the original store (`/api/reports/march` for standalone PostgreSQL, `/api/v1/reports/march` for Full Stack). Verify ID, revision and input digest. Stop on missing or mismatched receipts. Never resubmit or reapprove to recover.

**Terminal sample.** Restore the original folder and absolute `REPORT_DB`. With [v1.5.0–1.12.0](https://github.com/primitivesystemsdev/gh-fastapi-worker/blob/d05e0dd3f2b34780061a9a15c0b0a8937310ab74/README.md#read-the-sample-receipt), an operator can verify owner 1’s original private input with `python3 -EBS run_worker.py "$REPORT_DB" --confirm 1:march < approved.json`. Expect `pending` or the answer. Stop on error. [v1.2.0–1.4.0 check](https://github.com/primitivesystemsdev/gh-fastapi-worker/blob/94150d4a4f01ca657d730815aee2ab5c4fa81ddc/README.md#read-the-sample-receipt).

For `run_batch.py`, [recover the batch](#recover-a-batch-reply). For FastAPI stock or fixed batches, [recover in the original project](#recover-without-a-second-request).

Keep quick work inline. Use `BackgroundTasks` for expendable callbacks. [Compare a crash](https://primitivesystemsdev.github.io/examples/fastapi/) or [test it locally](#compare-backgroundtasks-locally).

Reuse a suitable worker. Retry only pure calculations. SQLite needs shared persistent disk on one machine. For PDFs, [use the saved invoice report](#build-an-invoice-pdf).

## Run the sample

Choose one. Ask before downloads, installs, edits or runs. Use fresh private folders outside uv workspaces, Python 3.11+, SQLite and uv where needed. Wheels require Bash or Zsh and `shasum` on macOS/Linux. Stop on errors.

- [Invoice CSV after restart](#download-an-invoice-csv)
- [Editable starter](#start-an-editable-app)
- [Full Stack FastAPI Template](#use-the-full-stack-fastapi-template) requires its own adapter.
- [Generate a sales router](#generate-the-router-from-a-wheel) and [test two owners](#test-the-router).
- [Invoice worker with app approval](#add-a-worker-to-an-existing-fastapi-app). Queue stored invoices after commit. [Finish one owner's report](#finish-one-approved-report).
- [Verify the standalone PostgreSQL ZIP](https://github.com/primitivesystemsdev/examples/releases/tag/fastapi-postgres-worker-e0ca0c25). Expect `{"minimumInvoices":2}`. [Mount routes](https://github.com/primitivesystemsdev/examples/blob/6cdbca399261ebd15e180f1d6adec24918782b22/python/postgres_reports/README.md#mount-the-routes). Save approved inputs before 202. Ask before schema changes or starting the worker for all owners.
- [NiceGUI 4.2.0](https://github.com/primitivesystemsdev/fastapi-background-worker/tree/8f8b6b38da1ecfeb0f85db525a946b983bfd946f/nicegui_match) checkout only. Reopen an invoice with two simulated owners sharing a key.
- [Streamlit weekly CSV](https://github.com/primitivesystemsdev/examples/blob/e8eae548cdc149db37161f39e7c05f79df351b52/python/stockroom/README.md#compare-an-on-time-delivery-with-a-delay-in-streamlit). Ask before reading files or serving locally. Compare dates without a queue. If work must outlive the app, review the worker and ask first.
- [Batch without installs](#try-one-batch-without-http) or [HTTP function](#run-your-own-function).
- [Stock forecast and PDF](#run-the-stock-forecast) or [BackgroundTasks](#test-backgroundtasks).

### Download an invoice CSV

Existing queue? Skip setup. Keep its worker. With the default 0.0.9 router, [review the signed-in download](https://github.com/primitivesystemsdev/examples/blob/27d716446b540898d1a32985320b66a4649aea30/python/first_worker/README.md#download-a-saved-invoice-csv).

**Fresh demo only.** Use CPython with FastAPI, Pydantic 2 and HTTPX. Choose one setup in an empty private folder outside the app.

- [Check v1.12.0](#check-the-extension). If `gh fastapi-worker --help` lists `init-invoice-csv`, run `gh fastapi-worker init-invoice-csv`. Review the ten files, then run `cd invoice-demo && python3 -EsB -m unittest -v check_invoice_csv`.
- Or save [wheel 0.0.10](https://github.com/primitivesystemsdev/examples/releases/download/python-worker-27d71644/primitive_fastapi_forecast_demo-0.0.10-py3-none-any.whl) (52,766 bytes).

```sh
(
  wheel=primitive_fastapi_forecast_demo-0.0.10-py3-none-any.whl
  printf '%s  %s\n' '341f5694b53f8664edc27644a947001ac5b091ca775d064b2d9c2d91952817e5' "$wheel" | shasum -a 256 -c - &&
    env -u PYTHONHOME PYTHONPATH="./$wheel" python3 -BPS \
      -c 'from first_worker.scaffold import main; main()' invoice-demo --invoice-csv &&
    cd invoice-demo &&
    python3 -EsB -m unittest -v check_invoice_csv
)
```

Expect `OK`. After restart, `GET /api/reports/march/download.csv` returns `125,yes,2` for owner 7 while owner 8 waits, then `126,no,` for owner 8. Temporary SQLite, no CSV file. Stop.

### Compare BackgroundTasks locally

Save before 202. Use FastAPI, Pydantic 2, HTTPX and the reviewed examples checkout. Require `export_after_callback` in `python/first_worker/check_receipt.py`.

```sh
(cd python && python3 -EsB -m first_worker.check_receipt)
```

Expect `125,yes,2` after a simulated crash. Only one approved report finishes. The other owner waits. Temporary queue. Stop if silent.

**CLI trial.** [Check v1.12.0](#check-the-extension). Use FastAPI and Pydantic 2.

```sh
gh fastapi-worker compare
```

Expect 2 normally, `null` on crash. Saved job: `pending`, then `succeeded` with 2 invoices. Other owner: 404. No port or existing queue opens.

### Start an editable app

**Lost March reply?** In the original demo with its absolute `REPORT_DB`, run `uv run --locked --group demo python -B demo.py receipt march` and stop. Never reapprove.

**New app.** Review the [starter and queue steps](https://github.com/primitivesystemsdev/fastapi-background-worker/blob/98ea8d5a5eded610eb98538f5adff7a4557352ca/README.md#keep-your-own-queue). Test a lost reply at its root.

```sh
uv run --locked --group demo python -B test_restart.py
```

Expect `pending`, then `succeeded` with `{"minimumInvoices": 2}`. Trial only. The queue is deleted.

To keep March, follow the queue steps above. Restore the printed `REPORT_DB` in each shell. For `pending`, require separate approval for that owner and report, the original worker and no active worker. `report_jobs work` can take another owner’s job.

- Only if `demo.py --help` lists `finish`, run `uv run --locked --group demo python -EBS demo.py finish march`. Recheck with `receipt march` above.
- [Older starter 8f8b6b38 or app handlers](https://github.com/primitivesystemsdev/fastapi-background-worker/blob/8f8b6b38da1ecfeb0f85db525a946b983bfd946f/README.md#finish-one-approved-report). Set `APPROVAL` to the original private approval JSON path. Check with `python3 -EBS finish_report.py "$REPORT_DB" < "$APPROVAL"`. Only for authorized `pending`, add `--work` before `<`. Recheck by GET. Stop if missing or mismatched.

**March demo CSV.** Require `succeeded` and `{"minimumInvoices": 2}`. Check `uv run --locked --group demo python -B demo.py --help`. With permission, append `--save-csv FILE` to the receipt command only if listed and the private path is new. Lost the save reply? With permission, append `--check-csv FILE` instead if listed. Otherwise compare the original regular file in Python with `b"payment_cents,matched,minimum_invoices\r\n125,yes,2\r\n"` for this sample only. Stop on error or mismatch. Never overwrite or resubmit.

Owner 1 is fictional. Authenticate and verify approvals in `create_app`. Test two owners sharing an ID. Only one finishes.

```sh
uv run --locked --group demo python -B test_finish_report.py
```

**Waiting worker.** [Prepare a fresh queue](https://github.com/primitivesystemsdev/fastapi-background-worker/blob/8f8b6b38da1ecfeb0f85db525a946b983bfd946f/README.md#start-the-worker-before-the-request). With permission for one job from **any owner**, run before approval.

```sh
uv run --locked --group demo python -EBS run_worker.py "$REPORT_DB" --max-jobs 1
```

It waits indefinitely. After `Ready for approved jobs.` send one approved request from another terminal. Substitute `--until-stopped` only with permission for ongoing pickup across owners. Ctrl+C finishes the current job. Wait for exit before restarting.

### Use the Full Stack FastAPI Template

**Already tried or unsure?** Pause POSTs and retries. Let in-flight requests settle. As the original owner, GET `/api/v1/reports/march` from the original store. If SQLite and PostgreSQL could both have accepted it, check each. Match ID, revision and input digest to the approval. A 404 in one proves nothing about the other. Stop on missing, conflicting or duplicate receipts. Finish pending work only where saved.

Choose one router. Keep the [template’s sign-in](https://github.com/primitivesystemsdev/examples/blob/661df5fcddd27bc9e89c51c9efddc5bcf7a5db11/python/postgres_reports/full_stack/README.md) and synced Python 3.14 backend.

**PostgreSQL.** [Verify v1.12.0](#check-the-extension) and find `init-full-stack` in `gh fastapi-worker --help`. Otherwise use the template guide’s manual ZIP steps. With permission, run outside the app in an empty private folder.

```sh
gh release download fastapi-template-reports-691756d6 \
  --repo primitivesystemsdev/examples --pattern fastapi-template-reports.zip &&
  gh fastapi-worker init-full-stack
```

Setup verifies the ZIP and opens no database. Follow `fastapi-template-reports/README.md` for an approved restart test on disposable PostgreSQL. Supply `TEST_REPORT_DSN` privately. Expect two invoices and a 404 for the other user. Stop there.

Get separate approval for edits, migrations, the grant, POST and worker. On the server bind `march` to the active owner’s UUID, reviewed revision, invoices of 50 and 75 cents and payment of 125 cents. POST once without a body. Then GET only. The worker serves all owners.

**SQLite.** Keep the original disk. For new apps [generate once](#generate-the-router-from-a-wheel) in `backend/`. [Mount with CurrentUser](https://github.com/primitivesystemsdev/examples/blob/dda84d396db470d98535420c7660cadd59888095/python/first_worker/full-stack-fastapi.md#mount-the-router). Skip that page’s wheel. Review its `check_full_stack.py` and save beside `app/`. Disable hooks that contact services.

```sh
uv run --offline --no-sync python -IB check_full_stack.py
```

Expect `pending`, then `succeeded` with two invoices. User two gets 404 twice. Stop before signed-in use.

### Add a worker to an existing FastAPI app

Already have `report_jobs/`? Skip setup. Keep the files, absolute queue path and IDs.

**uvx trial (v1.11.0).** Ask to download and run code, Python and dependencies. Use Git and uv in an empty private folder. Expect two invoices, then stop.

```sh
uvx --isolated --python 3.14 --from 'git+https://github.com/primitivesystemsdev/gh-fastapi-worker@7edcb5689744ee44728e74a694b26f3cc798b474' primitive-fastapi-worker demo
```

#### Check the extension

Use macOS or Linux, `env -S`, `python3` 3.11–3.14 and SQLite. Check `gh extension list` for `primitivesystemsdev/gh-fastapi-worker` v1.12.0 (`d05e0dd3`). Keep older installs with their guide and files. Stop if unsure.

Only if absent, [review v1.12.0](https://github.com/primitivesystemsdev/gh-fastapi-worker/blob/d05e0dd3f2b34780061a9a15c0b0a8937310ab74/README.md#install), ask before installing and verify the pin.

```sh
gh extension install primitivesystemsdev/gh-fastapi-worker --pin v1.12.0
```

Return to your chosen task. **Trial only?** Run `gh fastapi-worker demo` offline or `gh fastapi-worker recover` (v1.12.0, FastAPI and Pydantic 2). After a lost 202 only owner 1 finishes. Stop there.

**Keep a router?** Skip demos. With permission, [use the wheel](#generate-the-router-from-a-wheel) or run v1.12.0 in an empty private folder outside the app.

```sh
gh fastapi-worker init && gh fastapi-worker check
```

For a waiting worker, run `gh fastapi-worker add-runner && gh fastapi-worker check-runner` with permission before editing. No queue opens. The [operator](https://github.com/primitivesystemsdev/gh-fastapi-worker/blob/d05e0dd3f2b34780061a9a15c0b0a8937310ab74/README.md#try-it-in-two-terminals) runs one worker per queue for all owners. [Test the router](#test-the-router).

#### Generate the router from a wheel

Stop if creating or copying `report_jobs/` could hide `report_jobs.py` or another module.

Review [source](https://github.com/primitivesystemsdev/examples/tree/27d716446b540898d1a32985320b66a4649aea30/python). Save the [same 0.0.10 wheel](#download-an-invoice-csv) without running the demo. Use a fresh folder (Full Stack uses `backend/`) and the same CPython for setup, `init` and `work`.

```sh
wheel=primitive_fastapi_forecast_demo-0.0.10-py3-none-any.whl
printf '%s  %s\n' '341f5694b53f8664edc27644a947001ac5b091ca775d064b2d9c2d91952817e5' "$wheel" |
  shasum -a 256 -c - &&
  env -u PYTHONHOME PYTHONPATH="./$wheel" python3 -BPS -c 'from first_worker.scaffold import main; main()' report_jobs --app-jobs
```

#### Test the router

After setup, run `python3 -EB -m unittest -v report_jobs.test_jobs` in the same directory with FastAPI, Pydantic 2 and HTTPX. Otherwise, with permission to download dependencies, use an isolated environment.

```sh
uv run --isolated --no-project --with fastapi==0.168.3 --with httpx==0.29.0 \
  python -EB -m unittest -v report_jobs.test_jobs
```

Expect six passing tests with 0.0.10 or v1.12.0. Two owners request `may` with `{"amounts":[17,23]}`. Owner 7 gets `{"total":40}` from a fresh app. Owner 8 stays pending until ordinary pickup. The check ignores the POST response body. No account needed. Stop here for a trial.

**Own calculation?** Review [the sales adapter](https://github.com/primitivesystemsdev/examples/blob/dda84d396db470d98535420c7660cadd59888095/python/first_worker/app_jobs/README.md#adapt-the-calculation). Use a fresh queue, set `batch_model` and approve the validated `model_dump()` dictionary, including defaults. The worker must accept those same keys. Use a pure, repeatable calculation. Input and result each need a nonempty JSON object up to 64 KiB.

**Already have handlers and approved invoices?** Keep your routes. Follow [the starter’s guide](https://github.com/primitivesystemsdev/fastapi-background-worker/blob/8f8b6b38da1ecfeb0f85db525a946b983bfd946f/README.md#already-have-the-invoices-on-your-server). For a new project, review [handoff.py](https://github.com/primitivesystemsdev/fastapi-background-worker/blob/8f8b6b38da1ecfeb0f85db525a946b983bfd946f/handoff.py) and verify its SHA-256 (`0657c1b087a1e1bf3d3dd8c3b9f3dd4a3633b465c828f4d7534a9295377a32c4`). With permission, copy it beside the generated `report_jobs/` folder and use `ReportHandoff`. Keep your authentication and approval checks.

In the app’s synchronous handlers, keep CSRF checks. Load the immutable revision and ordered, approved batch from the authenticated owner’s stored payment request. Finish the app transaction before calling `reports.submit(owner, key, row.revision, row.batch)`. Even `return reports.submit(...)` inside `with db:` runs before the commit. Use a separate private SQLite file for the queue.

To check a lost POST reply, call `reports.receipt(owner, key, row.revision, row.batch)` with the original input and no fresh grant. Stop if the receipt is missing, mismatched or unavailable. A committed payment alone does not prove the request was queued. [test_payment_commit.py](https://github.com/primitivesystemsdev/fastapi-background-worker/blob/8f8b6b38da1ecfeb0f85db525a946b983bfd946f/test_payment_commit.py) covers a failed commit and a missing queue after commit.

**Need a new route instead?** Agree on the app changes first. Follow [Connect your existing app](https://github.com/primitivesystemsdev/examples/blob/dda84d396db470d98535420c7660cadd59888095/python/first_worker/app_jobs/README.md#connect-your-existing-app) to mount `report_jobs`. Get the stable owner ID (integer from 1 through `2**63 - 1` or `uuid.UUID`) from your authentication dependency on every read and submission, never from the body. Check explicit operator approval on the server for the exact owner, request ID, calculation revision and batch. Save the path and approved inputs before POST.

Initialize a private SQLite queue once for a new app, outside the release directory. To resume, keep the original queue. Use the same absolute `REPORT_DB` in both processes. Run one worker at a time.

#### Finish one approved report

Two owners can use `march`. Even with a one-job limit, `work` takes the oldest pending job for its revision across **all owners**. Lost POST reply? Read the original receipt as that owner and stop.

With separate permission for that pending report, stop other workers. In a separate process with the original reviewed release, pass the absolute path, typed owner, ID, revision and validated batch from the server's original approval. Preserve invoice order. Never rebuild approval from the queue or browser.

Use files from wheel 0.0.10 or extension v1.12.0 with `Jobs.work_approved`. Existing queues stay with their own release.

```python
from report_jobs.jobs import Jobs

def finish_one(database, owner, key, revision, batch):
    return Jobs(database).work_approved(owner, key, revision, batch)
```

`True` means saved. `False` means already saved. Check the receipt as the same owner. Stop on mismatch or error. Never switch to `work` to retry that ID.

To test two owners in a fresh router test environment, run these synthetic checks from the directory containing `report_jobs/`.

```sh
python3 -EB -m unittest -v report_jobs.test_jobs.ReportsTest.test_custom_report report_jobs.test_jobs.ReportsTest.test_pickup_by_owner_and_request_preserves_fifo
```

Older files without `work_approved`? Follow the original release's procedure. Never install a new worker over the queue. A zero exit alone cannot prove a report finished.

**Only work for another revision is pending?** Stop. Keep the file and journal. Do not initialize, edit rows or approve again. [Restore the reviewed release](https://github.com/primitivesystemsdev/examples/blob/dda84d396db470d98535420c7660cadd59888095/python/first_worker/app_jobs/README.md#recover-work-left-by-an-upgrade) and its Python environment in a separate directory. The SHA-256 of `report_jobs/calculation.py` must match `revision` on the original receipt. Even a line-ending change alters it. Stop if they differ. Use `work` only with permission to pick up any owner’s pending job for that revision.

### Build an invoice PDF

Review the [report example](https://github.com/primitivesystemsdev/fastapi-background-worker/tree/8f8b6b38da1ecfeb0f85db525a946b983bfd946f/pdf_export) and use the full starter checkout at that commit. The wheel, `init` and Copier omit it. With permission to run it and download packages, start from the repository root.

```sh
uv run --locked --group demo --with reportlab==5.2.0 --with pypdf==7.4.2 python -B -m pdf_export.test_restart
```

For a synthetic March payment of 125 cents across two invoices, a fresh app returns `pending`, `awaiting_pdf`, then the identical saved PDF, even if the build reply is lost.

For your own route, authorize the payment on every GET and pass the original snapshot to `report_pdf`. It only reads. On the worker, confirm operator approval for that exact snapshot. After the calculation, call `build_report_pdf` to save the file in the same queue database. If the reply is lost, read the original key before considering another build.

### Run your own function

Review the [source](https://github.com/primitivesystemsdev/examples/tree/fd7519f4472d08dab4a202c5c0379cceda1b114b/python) and download the [calculation wheel](https://github.com/primitivesystemsdev/examples/releases/download/python-worker-fd7519f4/primitive_fastapi_forecast_demo-0.0.1-py3-none-any.whl) into a fresh directory.

```sh
wheel=primitive_fastapi_forecast_demo-0.0.1-py3-none-any.whl
printf '%s  %s\n' 'ea6a5ef5d027f4a378414700f2dc27fd57f5f04f857e4c5c7fbed4de572c2592' "$wheel" |
  shasum -a 256 -c - &&
  env -u PYTHONPATH -u PYTHONHOME uvx --isolated --from "./$wheel" primitive-forecast-init my-worker --calculation
```

In the new `my-worker` project, read “Use a different calculation” in the README. Put one reviewed `INPUT` and a pure `calculate(batch)` in `first_worker/model.py`. Return a dictionary of 1–24 named integer totals. Keep `calculation.sqlite` private.

With permission, follow the README’s API setup and handoff in that directory. Run the commands from `my-worker`. The `primitive-forecast` CLI runs the stock demo. Save the ready `/calculations/{revision}` path. Submit once, only after the developer approves that batch and function. Check the receipt before pickup. For installed packages use the README’s `.venv` command. Verify `succeeded` and the expected totals at the saved path after restart. Stop the API and skip the forecast steps.

### Try one batch without HTTP

On macOS or Linux, use Bash or Zsh, `curl` and `shasum`. Keep the same Python interpreter across terminals. With permission, download and verify the ZIP in a private directory.

```sh
python3 -ISB -c 'import sqlite3, sys; sys.exit(sys.version_info < (3, 11))' &&
  batch=$(mktemp -d "$HOME/first-python-batch.XXXXXX") &&
  cd "$batch" && pwd &&
  curl -q --proto '=https' -fL -o first-python-batch.zip 'https://github.com/primitivesystemsdev/examples/releases/download/python-batch-0e1ad15e/first-python-batch.zip' &&
  printf '%s  %s\n' 'cb04fa31bd7037adbb9f428e6e82195ad35a80854304b832aead75340e2ae076' first-python-batch.zip | shasum -a 256 -c - &&
  python3 -ISB -m zipfile -l first-python-batch.zip
```

Stop on error or any name outside `first-python-batch/` or containing `..`. In the same shell, extract once.

```sh
python3 -ISB -m zipfile -e first-python-batch.zip . &&
  cd first-python-batch && pwd
```

Read the README and Python files before running them. Stop on unexpected files or names shadowing standard modules. Keep the sample timesheet or edit only `first_worker/model.py` for a pure, standard-library calculation. Keep a reviewed copy. Prepare once.

```sh
revision=$(python3 -EBS run_batch.py prepare) &&
  echo "$revision" &&
  python3 -EBS run_batch.py status "$revision"
```

Require `ready`. Save the folder and revision before approval. **Show the developer the input, function and revision. Stop for explicit approval.** In a new shell, return to that folder and set `revision` to the saved value. Run this once after approval, then check the receipt even if the reply was lost.

```sh
python3 -EBS run_batch.py approve "$revision"
```

#### Recover a batch reply

Wait for earlier commands to exit. In the original folder with `calculation.sqlite`, run `python3 -EBS -m first_worker receipt`. Never repeat setup or approval to recover. Require the saved revision. If only the `prepare` output was lost and approval was never attempted, save the reported revision and confirm `ready` with `status`.

Set `revision` to the saved value. Changes to `model.py` or `local.py` block new approvals and calculations. Other files are not checked. Restore the reviewed source before pickup.

- For `pending` or `succeeded`, run `python3 -EBS run_batch.py status "$revision"`. This can pick up an already saved answer. If still `pending` and approval is verified, run `python3 -EBS run_batch.py work "$revision"` once.
- For `unconfirmed` with verified approval and unchanged files, run `python3 -EBS -m first_worker receipt --recover "$revision"` to link an existing acceptance. Follow the returned state.
- On an error, mismatch, uncertain approval or any other state, stop for review.

Recheck `status` in a fresh process. Expect `succeeded` and, for the sample, `duplicates` 1, `minutes` 75 and `totalCents` 13500. Use one worker. Interrupted work can repeat before the answer is saved. Keep one batch per private folder. Stop here. The ZIP has no FastAPI app.

### Run the stock forecast

Review the [source](https://github.com/primitivesystemsdev/examples/tree/db3a27deae01b0d5a84c44f75953ffe00c5deb88/python). Download [the wheel](https://github.com/primitivesystemsdev/examples/releases/download/python-worker-db3a27de/primitive_fastapi_forecast_demo-0.0.0-py3-none-any.whl) into a fresh directory. From there, check it against this trusted guide. For a PDF, put `--with-pdf` before `my-worker`.

```sh
wheel=primitive_fastapi_forecast_demo-0.0.0-py3-none-any.whl
printf '%s  %s\n' 'c4546ccfcb13d163fe56141fc0017ef5c3bf761082884775e7db217ca7f622fe' "$wheel" |
  shasum -a 256 -c - &&
  env -u PYTHONPATH -u PYTHONHOME uvx --isolated --from "./$wheel" primitive-forecast-init my-worker
```

After setup succeeds, open `my-worker` in both terminals. Keep `first-worker.sqlite` private. It holds both local grants. For Python without a server, follow “Run the worker without HTTP” in the generated README and stop here. Use a fresh project for each path.

For FastAPI, install once in the new project. Use `.venv/bin/python` throughout this walkthrough, even if the generator suggests `uv run`.

```sh
uv venv .venv &&
  uv pip install --python .venv/bin/python --only-binary :all: -r pyproject.toml
```

With permission to start the local API, run this in terminal 1. For the [BackgroundTasks test](#test-backgroundtasks), use that section’s server command instead.

```sh
.venv/bin/python -E -m first_worker serve
```

In terminal 2, wait for startup and check the stock.

```sh
.venv/bin/python -E -m first_worker status
```

Require `ready` with 300 units. Save the GET path and its last segment, the revision, **before approval**. For a worker that starts first, follow [Wait for one approval](#wait-for-one-approval) instead. Otherwise run the next command once, only with the developer’s approval for this calculation.

```sh
.venv/bin/python -E -m first_worker approve-local
```

Expect HTTP 202 with the same path in `Location`. For a lost or uncertain reply, switch to [recovery](#recover-without-a-second-request). Wait for `Retry-After` (five seconds), then repeat `status`. For manual pickup, require HTTP 200 with `pending`. Stop the API with Ctrl+C and run this in terminal 2.

```sh
.venv/bin/python -E -m first_worker work
```

Restart `serve` in terminal 1. Check `status` after the last retry interval. Require `succeeded` at the saved path with 49,415 stockouts and 1,319,085 units of unmet demand. Stop the demo server.

## Wait for one approval

After saving the ready revision, leave the API running without `--background-tasks`. In terminal 2, run

```sh
.venv/bin/python -E -m first_worker work --wait-for-approval 60
```

Only after the developer approves, run `.venv/bin/python -E -m first_worker approve-local` once in a third terminal in the project. Check the 202 path. If the reply is lost, follow [recovery](#recover-without-a-second-request). Worker exit 3 means pickup timed out. Check status before starting another worker. Never approve twice to restart pickup. Verify the same result as above.

## Save an optional PDF

For the original stock example with `--with-pdf`, wait for success and the worker to exit. The build can finish pending work if you run it early. Stop the API. With permission to install the PDF dependencies and write a file, run `uv run --script forecast_pdf.py build`, then `python3 forecast_pdf.py save`. Compare the SHA-256 values. If the build response was lost, try `save` first. For `shop.py`, follow the generated README and pass the saved revision to both commands.

## Wait from a script

With the API and a worker running, honor the last `Retry-After`, then run

```sh
.venv/bin/python -E -m first_worker status --wait 60
```

This only sends GETs. Exit 0 prints the result JSON. Exit 3 means the deadline passed. Exit 1 needs review. Never put approval in the polling script.

## Recover without a second request

Stop the API and worker. Return to the **original** FastAPI project. Substitute its original interpreter for `.venv/bin/python` if different. Never replace files or approve again to recover a reply.

Check `.venv/bin/python -E -m first_worker --help`. If `receipt` is missing, restart the API, use the original `status` command and stop for review on `unconfirmed`. Otherwise run

```sh
.venv/bin/python -E -m first_worker receipt
```

This reads the saved state without refreshing it. Require the revision saved before approval. Stop if it differs, approval is uncertain or any command fails.

- For `succeeded`, stop pickup. Restart the API and use `status` to read the result.
- For `pending`, skip recovery. With the worker stopped, run `.venv/bin/python -E -m first_worker work` once, then restart the API and check `status`.
- Only for `unconfirmed` with verified approval and unchanged files, replace `REVISION` with that exact revision and run `.venv/bin/python -E -m first_worker receipt --recover REVISION`. This links an existing acceptance. Exit 0 can mean it was already linked. Follow the returned state above. If recovery fails, stop.
- For `ready` after an uncertain approval or any other state, stop and review.

## Test BackgroundTasks

In a fresh project with the same setup, run `.venv/bin/python -E -m first_worker serve --background-tasks` instead of plain `serve` and approve once as above. Wait at least five seconds, then run `status` or `status --wait`. Expect success without manual `work`. Stop the server.

A crash interrupts the callback. Restarting the API won't resume it. Only if the callback stopped and the saved request is pending, run `work`. Ctrl+C may wait for completion. Keep sustained CPU work outside the API.

## Resume with the original calculation

Setup records the exact bytes of `first_worker/local.py` and, if present, `first_worker/model.py`. Keep other imports and packages stable. If an edit blocks pickup, restore the originals and restart. Check that revision with `status`. Use `work` only if pending. Finished results stay readable.

For unversioned jobs, require the original reviewed setup or leave them pending. For stale caches, restart a clean copy without `__pycache__`. Keep the same private database.

## Change the calculation

This test changes the stock forecast. For a different input or result, [run your own function](#run-your-own-function).

Before starting the API in a new project, open `first_worker/local.py`. Use `-B` when trying a known input to avoid writing a Python cache between edits.

```sh
.venv/bin/python -E -B -c '
from first_worker.local import calculate
print(calculate(300))'
```

Expect 100,000 trials, 49,415 stockouts and 1,319,085 units of unmet demand. Change `seed * 21` to `seed * 20` inside `calculate` to lower the daily maximum by one. Run it again. Require 31,002 stockouts and 645,685 units of unmet demand. Repeat the stop and restart test with this project. Check the saved result against that second answer.

## Adapt it to the app

For varying inputs, [use the authenticated router](#add-a-worker-to-an-existing-fastapi-app). The stock demo validates three integers. Review `forecasts.py` and `forecast_routes.py` and agree on edits first. Keep the app’s database, auth and review. Replace both demo grants. Check ownership on each read and approve the exact request. Save before 202 and assign a worker.

Workers may repeat calculations. Keep external effects out. No hosting needed. Report runs, edits and untested steps.

## Reproduce the earlier Git project

Only to reproduce the [older sample](https://github.com/primitivesystemsdev/examples/tree/835102e4cc923c1a227e8373bdd17cffe2340f5c/python), substitute this for the wheel setup. It requires Git and lacks `receipt`.

```sh
uvx --isolated --from 'git+https://github.com/primitivesystemsdev/examples.git@835102e4cc923c1a227e8373bdd17cffe2340f5c#subdirectory=python' primitive-forecast-init my-worker
```
