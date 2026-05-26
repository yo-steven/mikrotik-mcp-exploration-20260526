# mikrotik-mcp-exploration-20260526

This repo is a learning experiment by Steven Li based on [jeff-nasseri/mikrotik-mcp](https://github.com/jeff-nasseri/mikrotik-mcp).

It is not affiliated with the original project. It records one day's experiment with the codebase.

## What's different from upstream

- Added `src/mcp_mikrotik/sanitize.py` with a `sanitize_command()` function. It doubles double-quotes (RouterOS convention), strips semicolons, and removes newlines.
- Modified `src/mcp_mikrotik/mikrotik_ssh_client.py` to call `sanitize_command()` before sending every command to the device.
- Added `tests/unit/test_sanitize.py` with seven test cases covering quote escaping, semicolon removal, newline removal, injection patterns, and empty input.
- 3 files changed, roughly 80 lines added.

## Status

This repo is not maintained. Issues filed here will not be addressed. If you want the maintained version of the project, use [the upstream repo](https://github.com/jeff-nasseri/mikrotik-mcp).

If something here is useful, port it upstream yourself or open an issue on the upstream repo with a link to this work.

The original project workflow files are stored in `UPSTREAM_WORKFLOWS_DISABLED/` for reference. They are not active in this snapshot.

## License

The original LICENSE file is preserved verbatim in this repository.

## Upstream attribution

Original project: jeff-nasseri/mikrotik-mcp
Upstream commit at fork time: 2420b85215394857b1798d90bd86e0c2090a30f4
