# Slow test machine status

Generated 2027-01-01T17:16:22Z

**14 flagged** · 7 clear · 7 stale · 0 with insufficient data

**552 distinct checks in 48 h.** Latest completion 2027-01-01T16:09:29Z. This poll removed 0 repeated job IDs and 282 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 19 | 4 | 1 | 2027-01-01T12:56:14Z |
| wshctr-halobox-b13-01 | Flagged | open | 12 | 5 | 0 | 2027-01-01T10:52:49Z |
| wshctr-halobox-b48-05 | Flagged | open | 17 | 11 | 3 | 2027-01-01T13:17:26Z |
| wshsh1 | Flagged | open | 28 | 6 | 0 | 2027-01-01T13:38:43Z |
| wshsh11 | Flagged | open | 15 | 22 | 2 | 2027-01-01T12:19:51Z |
| wshsh14 | Flagged | open | 20 | 13 | 2 | 2027-01-01T15:15:55Z |
| wshsh15 | Flagged | open | 15 | 8 | 3 | 2027-01-01T07:15:16Z |
| wshsh16 | Flagged | open | 18 | 13 | 2 | 2027-01-01T16:09:29Z |
| wshsh2 | Flagged | open | 19 | 11 | 3 | 2027-01-01T12:57:42Z |
| wshsh3 | Flagged | open | 21 | 6 | 3 | 2027-01-01T11:26:03Z |
| wshsh4 | Flagged | open | 18 | 11 | 3 | 2027-01-01T11:54:51Z |
| wshsh5 | Flagged | open | 17 | 13 | 2 | 2027-01-01T14:04:01Z |
| wshsh6 | Flagged | open | 16 | 20 | 3 | 2027-01-01T13:30:00Z |
| wshsh8 | Flagged | open | 19 | 17 | 2 | 2027-01-01T14:40:45Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 38 | 1 | 0 | 2027-01-01T12:53:09Z |
| CS-ROC-DT043 | Clear | — | 47 | 1 | 2 | 2027-01-01T14:14:14Z |
| CS-RORDMZ-DT218 | Clear | — | 37 | 1 | 0 | 2027-01-01T12:53:28Z |
| CS-RORDMZ-DT238 | Clear | — | 42 | 1 | 0 | 2027-01-01T12:49:35Z |
| CS-RORDMZ-DT240 | Clear | — | 39 | 1 | 0 | 2027-01-01T10:58:07Z |
| CS-RORDMZ-DT242 | Clear | — | 46 | 0 | 0 | 2027-01-01T10:58:33Z |
| CS-RORDMZ-DT244 | Clear | — | 49 | 0 | 0 | 2027-01-01T13:02:17Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164427337378](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337378) | 2027-01-01T06:42:45Z | 4 | success |
| [164486298273](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298273) | 2027-01-01T10:11:36Z | 4 | success |
| [164486298744](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298744) | 2027-01-01T10:36:52Z | 5 | success |
| [164486298743](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298743) | 2027-01-01T11:09:51Z | 4 | failure |
| [164555867262](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164555867262) | 2027-01-01T12:56:14Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164427337417](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337417) | 2027-01-01T06:27:48Z | 5 | success |
| [164427337679](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337679) | 2027-01-01T06:30:07Z | 5 | success |
| [164427337616](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337616) | 2027-01-01T06:36:52Z | 5 | success |
| [164427337719](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337719) | 2027-01-01T06:43:21Z | 5 | success |
| [164508464652](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164508464652) | 2027-01-01T10:52:49Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164215900530](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900530) | 2026-12-31T20:53:58Z | 11 | success |
| [164365822152](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164365822152) | 2027-01-01T04:05:10Z | 11 | failure |
| [164427336960](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427336960) | 2027-01-01T06:35:06Z | 11 | success |
| [164427337656](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337656) | 2027-01-01T07:07:38Z | 12 | failure |
| [164555867176](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164555867176) | 2027-01-01T13:17:26Z | 12 | failure |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164486298448](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298448) | 2027-01-01T10:31:59Z | 7 | success |
| [164486298739](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298739) | 2027-01-01T10:41:11Z | 6 | success |
| [164508464745](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164508464745) | 2027-01-01T10:58:31Z | 7 | success |
| [164555867887](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164555867887) | 2027-01-01T12:59:40Z | 5 | success |
| [164572212474](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164572212474) | 2027-01-01T13:38:43Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164427336687](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427336687) | 2027-01-01T06:48:39Z | 22 | success |
| [164486297748](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486297748) | 2027-01-01T10:21:53Z | 22 | failure |
| [164486298627](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298627) | 2027-01-01T11:11:45Z | 22 | failure |
| [164529388153](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164529388153) | 2027-01-01T12:10:07Z | 22 | cancelled |
| [164544720297](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164544720297) | 2027-01-01T12:19:51Z | 23 | cancelled |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164427337445](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337445) | 2027-01-01T06:25:27Z | 13 | success |
| [164427337733](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337733) | 2027-01-01T06:43:05Z | 13 | success |
| [164484502727](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164484502727) | 2027-01-01T09:14:34Z | 13 | success |
| [164486298346](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298346) | 2027-01-01T12:02:00Z | 13 | failure |
| [164597455280](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164597455280) | 2027-01-01T15:15:55Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164215900198](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900198) | 2026-12-31T20:43:42Z | 8 | success |
| [164215900882](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900882) | 2026-12-31T20:47:20Z | 8 | success |
| [164215901049](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215901049) | 2026-12-31T21:20:15Z | 8 | failure |
| [164365821652](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164365821652) | 2027-01-01T03:40:54Z | 7 | failure |
| [164427337034](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337034) | 2027-01-01T07:15:16Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164215901140](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215901140) | 2026-12-31T20:56:28Z | 13 | success |
| [164427337206](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337206) | 2027-01-01T06:16:05Z | 13 | success |
| [164427337655](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337655) | 2027-01-01T06:25:32Z | 13 | success |
| [164427337545](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337545) | 2027-01-01T06:58:40Z | 12 | failure |
| [164616890877](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164616890877) | 2027-01-01T16:09:29Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164415887179](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164415887179) | 2027-01-01T06:09:40Z | 11 | failure |
| [164427336810](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427336810) | 2027-01-01T06:15:52Z | 12 | success |
| [164427337596](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337596) | 2027-01-01T08:19:15Z | 11 | failure |
| [164486298292](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298292) | 2027-01-01T11:59:30Z | 11 | failure |
| [164555868515](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164555868515) | 2027-01-01T12:57:42Z | 11 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164366022075](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164366022075) | 2027-01-01T03:48:57Z | 5 | cancelled |
| [164382018051](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164382018051) | 2027-01-01T04:24:08Z | 5 | failure |
| [164427337296](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337296) | 2027-01-01T08:08:36Z | 10 | failure |
| [164486298742](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298742) | 2027-01-01T10:23:20Z | 9 | success |
| [164486298525](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298525) | 2027-01-01T11:26:03Z | 6 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164215900179](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900179) | 2026-12-31T20:38:39Z | 13 | success |
| [164215900544](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900544) | 2026-12-31T22:41:30Z | 11 | failure |
| [164427337447](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337447) | 2027-01-01T06:26:16Z | 11 | success |
| [164427337660](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337660) | 2027-01-01T06:59:19Z | 11 | failure |
| [164486297901](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486297901) | 2027-01-01T11:54:51Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164427337567](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337567) | 2027-01-01T06:24:57Z | 14 | success |
| [164427337508](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337508) | 2027-01-01T06:40:29Z | 13 | success |
| [164486298610](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298610) | 2027-01-01T12:23:41Z | 13 | failure |
| [164555868036](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164555868036) | 2027-01-01T13:17:52Z | 14 | failure |
| [164572213533](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164572213533) | 2027-01-01T14:04:01Z | 12 | cancelled |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164150834910](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834910) | 2026-12-31T18:41:51Z | 20 | failure |
| [164215899974](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215899974) | 2026-12-31T21:04:35Z | 20 | success |
| [164427337069](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337069) | 2027-01-01T07:09:07Z | 21 | failure |
| [164486298508](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298508) | 2027-01-01T12:09:18Z | 20 | failure |
| [164555867907](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164555867907) | 2027-01-01T13:30:00Z | 21 | cancelled |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164427337062](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337062) | 2027-01-01T07:15:47Z | 17 | failure |
| [164486298396](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298396) | 2027-01-01T10:38:50Z | 17 | failure |
| [164508463821](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164508463821) | 2027-01-01T11:01:26Z | 17 | cancelled |
| [164555867064](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164555867064) | 2027-01-01T13:25:49Z | 18 | success |
| [164584145649](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164584145649) | 2027-01-01T14:40:45Z | 20 | cancelled |

</details>

[Run 292](https://github.com/auppari81/slow-machine-detector/actions/runs/53169318923) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
