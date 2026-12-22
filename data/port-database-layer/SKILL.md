---
name: port-database-layer
description: Port ORM models, repositories and SQL queries to Go database/sql while preserving NULL semantics, transactions and row ordering. Use when replacing SQLAlchemy, Prisma, ActiveRecord, Eloquent or JPA data access with Go.
---

# Port a Database Layer to Go

ORMs hide connection pooling, `NULL` decoding, transaction rollback, and implicit ordering. When porting to Go's `database/sql`, make every one of those behaviors explicit and prove database state changes with `--db-reset` and `--db-dump`.

## When to use

- Replacing ORM repositories or raw SQL helpers with Go `database/sql`.
- Debugging missing rows, `NULL` scan panics, leaked connections, or non-deterministic query ordering.
- Verifying that a Go service leaves the database in the exact state the original did.

## Inspect the original

- List every query's SQL dialect, placeholder style (`?`, `$1`, `@p1`), transaction isolation level, and retry-on-deadlock logic.
- Check nullable columns and default values: does the ORM return `None`/`null` or an empty string when a column is SQL `NULL`?
- Check implicit `ORDER BY` clauses, soft-delete scopes (`WHERE deleted_at IS NULL`), and timezone storage (`TIMESTAMPTZ` vs UTC naive timestamps).
- Check whether "not found" returns `nil`/404 vs an error.

## Go traps and fixes

1. **Ignoring `rows.Err()`, leaking `rows`, or misclassifying `sql.ErrNoRows`.** Always `defer rows.Close()` immediately after checking `QueryContext`, and always check `rows.Err()` after the loop. Distinguish `errors.Is(err, sql.ErrNoRows)` from real I/O errors.
2. **Scanning SQL `NULL` into non-pointer Go scalars fails.** Scan nullable columns into `sql.NullString`, `sql.NullInt64`, or `*T`.

```go
type Account struct {
	ID       int64
	Nickname *string
}

func findAccount(ctx context.Context, db *sql.DB, id int64) (*Account, error) {
	var a Account
	var nick sql.NullString
	err := db.QueryRowContext(ctx, "SELECT id, nickname FROM accounts WHERE id = ?", id).Scan(&a.ID, &nick)
	if errors.Is(err, sql.ErrNoRows) {
		return nil, nil
	}
	if err != nil {
		return nil, err
	}
	if nick.Valid {
		a.Nickname = &nick.String
	}
	return &a, nil
}
```

3. **Leaking transactions on early return or panic.** Defer `tx.Rollback()` right after `BeginTx`; after a successful `tx.Commit()`, rollback is a harmless no-op (`sql.ErrTxDone`).

```go
func withTx(ctx context.Context, db *sql.DB, fn func(*sql.Tx) error) error {
	tx, err := db.BeginTx(ctx, nil)
	if err != nil {
		return err
	}
	defer func() { _ = tx.Rollback() }()
	if err := fn(tx); err != nil {
		return err
	}
	return tx.Commit()
}
```

## Prove it with go-anything

Reset the database before each recorded case and dump its state after each case so `app replay` compares both the output and the persisted rows:

```sh
go-anything app record --http --db-reset "sqlite3 app.db < seed.sql" --db-dump "sqlite3 app.db .dump" . -- python3 server.py
go-anything app replay --http . --build ./go/app/app
go-anything obligations --evidence .
go-anything gate ./go/repo-go
```

## Checklist

- [ ] Every `QueryContext` closes `rows` and checks `rows.Err()` after `rows.Next()`.
- [ ] `sql.ErrNoRows` maps to the exact not-found behavior of the original, not a 500 error.
- [ ] Every nullable column scans via `sql.Null*` or a pointer type.
- [ ] Every write transaction defers `tx.Rollback()` and propagates `ctx`.
- [ ] `app record --db-reset --db-dump` and `app replay` match on both response and final DB dump.

## Does not cover

- Partial update payloads (`null` vs omitted): see [port-partial-updates](../port-partial-updates/SKILL.md).
- 64-bit integer IDs serialized to JSON: see [verify-json-ids](../verify-json-ids/SKILL.md).
- Local file-backed state and atomic file saves: see [verify-file-state](../verify-file-state/SKILL.md).
