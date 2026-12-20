# journal-count

Rank noisy systemd services from journalctl JSON logs.

Pipe `journalctl -b -o json` to count records for the current boot. Messages are never printed.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 journal-count.py < example.txt
```

```text
2 cups.service
1 kernel
```

Replace example.txt with your own input or pipe text to the script.

## Test

Run `python3 test_cli.py` to check the command line examples.

## Input notes

User services often share the system unit user@1000.service. Prefer _SYSTEMD_USER_UNIT when present so unrelated desktop services get their own counts.
