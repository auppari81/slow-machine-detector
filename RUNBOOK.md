# Operating the detector

## Triage a runner

Open the alert's linked jobs in time order. Compare their `Driver / GPU sanity check` timings with a passing job on a different runner carrying the same label. Check which step actually failed. A slow sanity check can coexist with an unrelated test failure.

| Status | Operator interpretation |
| --- | --- |
| Flagged | At least two checks finished in 48 hours and the median crossed the threshold. Inspect the linked jobs. |
| Clear | Fresh checks put the median below two seconds. A previously open incident appears under **Recovered** for this poll. |
| Insufficient data | Only one check finished in 48 hours. Wait for a second check before judging the machine. |
| Stale | The runner produced no timed check in 48 hours. Check whether the runner is still receiving jobs. An existing incident stays open. |

The **Incident** column tracks detector state across polls. Each machine gets one GitHub issue. If the machine clears and is flagged again while its issue is open, the new evidence is added as a comment. Review the evidence and close the issue manually after confirming recovery; the next flag after that opens a new issue.

## Local run and replay

Use Python 3.12. For a live check, set `GITHUB_TOKEN` or `GH_TOKEN` to a token that can read public Actions metadata.

```sh
python3 detector.py run --state-dir state --out out
python3 scripts/pull_history.py
python3 detector.py replay --data data/jobs --out out
python3 detector.py replay --data data/jobs --exclude-overlaps --out out/checked
```

Reuse the same state directory across live runs. Read `out/status.md` for current flags and recoveries, `out/alert.md` for new flags, and `out/issue-*.md` for the per-machine issue bodies. Replay works offline from one JSON file per run. Read the window tables in `out/replay.md` or use `out/replay.json` for counts.

For an early-warning check, read `outcomes_at_start` in the replay JSON. Only jobs finished strictly before the next job started can contribute to its flag. A missing start time or a start after completion goes in `unknown`. The existing `outcomes` field measures the flag state just before job completion. Check the coverage counts before interpreting catches or false alarms.

### Incomplete GitHub pages

The original capture has 3,357 run files. In 49, a job ID appears more than once. Repeated rows can hide missing jobs even when the row count matches GitHub's advertised total. The default replay retains the archived sample and counts each timed job once. The second command drops each affected run. The JSON report lists their run IDs under `archive.runs_with_repeated_job_ids`.

The collector verifies distinct IDs and a stable total across pages. If a run's combined job listing is inconsistent, it requests each numbered attempt separately. If those pages still disagree, the live run fails before saving its checkpoint. [GitHub's workflow job endpoints](https://docs.github.com/en/rest/actions/workflow-jobs#list-jobs-for-a-workflow-run-attempt)

Use this command to investigate one affected archive. The repair directory contains replacement files only. Each includes the source file's SHA-256, fetch time and the latest captured attempt. Keep the original archive for reproducing the published counts. Later reruns can add jobs.

```sh
python3 scripts/pull_history.py --repair-to out/repairs --run-id 44770876688
```

## Scheduled run

GitHub never fired the `cron` schedule in `detect.yml` on this repo, so each run starts the next one: the `rearm` job waits 2 hours, then runs `gh workflow run detect.yml`. Nothing runs outside GitHub. If the start fails 3 times, the run fails and GitHub emails the owner. If GitHub loses the runner during the wait, the chain stops with no email; start one run by hand to restart it. The cron line stays as a backup. To run it manually, open **Actions**, select the detector workflow, then **Run workflow**. Read the run summary for current status. The `detector-data` branch holds history, checkpoint, previous flags and the published status. The workflow token needs write access to contents and issues in this repository.

The live scan lists completed workflows created since the calendar day before its last successful poll. A long-running workflow or a late rerun can complete outside that lookback and be missed. The replay reads archived run files directly.

## Failure lookup

| Failure | What you see | What to do |
|---|---|---|
| API 5xx | A GitHub request still fails after retries. | Check GitHub Actions service status. Rerun when requests succeed. |
| Rate limit | HTTP 403 or 429 with a reset time. | Wait until the reported reset, then rerun with an authenticated token. |
| Incomplete history pull | A run is skipped because IDs repeat, totals change, or a page ends early. | Retry a missing run. For an affected cached file, use the separate repair directory above. |
| 401/403 | A request fails with an authentication or permission error. | Check the token is valid and can read TheRock's public Actions data. |
| Step renamed | `step 'Driver / GPU sanity check' not found … renamed?` | Inspect the steps of a recent labeled job. Verify the replacement measures the same check before updating `STEP`. |
| No data in 48 h | `no windows-gfx1151 sanity-step data in 48 h: label renamed or CI idle?` | Check for completed Windows jobs with timed sanity steps. If CI was idle, rerun after one finishes. |
| Label renamed | The same 48-hour error occurs while Windows jobs are completing. | Inspect a recent job's runner labels. Confirm the new label covers the same machines, then update `LABEL`. |
| Push rejected | State publication fails after an issue may have been opened. | Check branch permissions and existing issues. A retry from the old checkpoint adds the same evidence as a comment on the open issue. |
| Issue update failed | `gh issue list`, `create` or `comment` failed; state was not saved. | Enable Issues and check issues write access, then rerun: machines whose issue was already opened get a comment, the rest get an issue. |

## Practice a failed poll

```sh
python3 -m scripts.drill
```

The drill runs locally against staged job metadata. It checks the first alert, a repeated poll, checkpoint preservation during a collection failure, and recovery on the next successful poll. A failed expectation returns a nonzero exit code. The same command runs in CI. To verify hosted issue delivery, state publication and notification settings, inspect the first scheduled run after deployment.

## Rollback

Revert the faulty code commit and rerun the workflow. Operational state lives on `detector-data`; reverting code preserves its history.
