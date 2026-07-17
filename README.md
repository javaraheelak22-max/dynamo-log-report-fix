# dynamo/log-report

A Terminal-Bench 2 (Harbor) task. The agent parses an Apache-style access log
into a small JSON summary report. This repo is the repaired version of a task
whose original authoring was broken across format, environment, verifier, and
instruction.

## Overview

The agent is given `/app/access.log` and must write `/app/report.json`, a single
JSON object with exactly three keys:

- `total_requests` (int): number of non-empty request lines in the log
- `unique_ips` (int): number of distinct client IPs (first field of each line)
- `top_path` (str): most-requested path (tie broken lexicographically smallest)

For the shipped fixture the correct answer is
`{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}`.

## Approach

Read the log line by line: count non-empty lines, collect the first whitespace
field of each into a set for the IP count, extract the request target from the
quoted HTTP request line and tally per path, then pick the most frequent path.
The reference solution lives in `solution/` (`solve.sh` calls `solve.py`) and is
never copied into the agent image.

## Environment

Single image built from `environment/Dockerfile`, based on
`python:3.13-slim-bookworm` pinned by `@sha256` digest. It installs the pinned
verifier dependencies (`pytest`, `pytest-json-ctrf`) and copies only
`access.log` into `/app`. No solution or ground-truth files are baked in.

## Verification

After the agent finishes, Harbor overlays `tests/` and runs `tests/test.sh`,
which runs pytest and writes `reward.txt` (1/0) and `ctrf.json` to
`/logs/verifier/`. `tests/test_outputs.py` has one assertion per instruction
success criterion and checks the real computed values, not just that the file
exists.

## Calibration

```
harbor run -p log-report -a oracle     # reward 1.0
harbor run -p log-report --agent nop   # reward 0.0
```
