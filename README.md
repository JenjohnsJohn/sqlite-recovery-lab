# sqlite-recovery-lab

Restore a known SQLite snapshot to a fresh in-memory connection.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Create an in-memory sqlite3 database, run `migrate(db)`, commit and call `snapshot(db)`. Keep that connection open. After a later change, call `snapshot(saved)` to inspect a separate restored copy. Close both copies when done.

## Limitations

A rehearsal with healthy databases only. Memory copies disappear at exit. Use durable versioned backups for actual recovery and never overwrite a damaged source.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
