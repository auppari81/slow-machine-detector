# Slow GPU runner detector for ROCm CI

When a Windows test fails, is the same runner slow on other jobs? This monitor groups public ROCm/TheRock jobs by runner, times the `Driver / GPU sanity check` step and links the jobs that triggered a flag. A CI operator can inspect those jobs before deciding whether to retry the test or investigate the machine. The original report identified slow GPU startup on Windows gfx1151 runners. [TheRock issue #10629](https://github.com/ROCm/TheRock/issues/10629)

## Try an incident locally

From the repository root with Python 3.12, run the offline drill. It uses the same collection, checkpoint and alert code as the scheduled job. It needs no credentials or package installation.

```sh
python3 -m scripts.drill
```

Watch a runner flag, repeat a poll, interrupt collection and check whether the next successful poll recovers it. CI runs the drill on pushes and pull requests. [Operator runbook](RUNBOOK.md)

## What the replay found

The rule was frozen using December 10 data. It flags a runner with at least two timed checks when the median of its last five available checks reaches two seconds. The historical check below uses jobs completed November 12 through December 9, 2026, on 20 runners. Each job is scored using only checks completed before it started.

| Historical sample | Timed jobs | Failed jobs starting on flagged runners | Failed jobs starting on unflagged runners |
| --- | ---: | ---: | ---: |
| All archived runs | 28,932 | 1,532 / 9,877 (15.51%) | 214 / 19,055 (1.12%) |
| Excluding 49 runs with repeated job IDs | 17,728 | 1,067 / 6,359 (16.78%) | 161 / 11,369 (1.42%) |

**All 12 issue-listed slow runners and all four listed healthy runners crossed the threshold at least once** in both samples. That makes a flag a reason to inspect the job evidence. These rates measure association with job failure. They do not establish its cause. Historical replay sees each job at completion. The two-hour monitor sees jobs after their workflow completes, so brief flags can clear between polls.

## How it operates

The scheduled workflow reads public job metadata for the `windows-gfx1151-gpu-rocm` label in `multi_arch_ci.yml`. It requires two checks in the last 48 hours to declare a current condition. A gap longer than 48 hours starts a new sample. If a flagged runner stops reporting, its incident stays open until fresh checks establish recovery.

GitHub Actions opens one issue per flagged machine in the detector's own repository. If that machine is flagged again while its issue is open, the new evidence is added as a comment. A successful run publishes [machine status on the detector-data branch](../../blob/detector-data/status.md). The link becomes available after the first publication.

```sh
python3 -m unittest discover -s tests -v
python3 detector.py run --state-dir state --out out              # reads public Actions metadata
python3 scripts/pull_history.py                                  # historical capture using gh
python3 detector.py replay --data data/jobs --out out/all
python3 detector.py replay --data data/jobs --exclude-overlaps --out out/checked
```

The local run accepts `GITHUB_TOKEN` or `GH_TOKEN` and writes `out/status.md`. Replays write Markdown and JSON reports with archive coverage, false alarms and job outcomes. The archived inputs are separate from the small offline drill.

Independent student project using public data. No affiliation with AMD.
