# Slow test machine status

Generated 2027-01-01T20:56:35Z

**14 flagged** · 7 clear · 7 stale · 0 with insufficient data

**501 distinct checks in 48 h.** Latest completion 2027-01-01T16:09:29Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 19 | 5 | 1 | 2027-01-01T14:45:05Z |
| wshctr-halobox-b13-01 | Flagged | open | 16 | 5 | 0 | 2027-01-01T14:38:03Z |
| wshctr-halobox-b48-05 | Flagged | open | 16 | 12 | 3 | 2027-01-01T14:43:10Z |
| wshsh1 | Flagged | open | 26 | 6 | 0 | 2027-01-01T14:30:04Z |
| wshsh11 | Flagged | open | 13 | 22 | 2 | 2027-01-01T12:19:51Z |
| wshsh14 | Flagged | open | 21 | 13 | 2 | 2027-01-01T15:15:55Z |
| wshsh15 | Flagged | open | 10 | 8 | 3 | 2027-01-01T07:15:16Z |
| wshsh16 | Flagged | open | 15 | 13 | 3 | 2027-01-01T16:09:29Z |
| wshsh2 | Flagged | open | 15 | 11 | 3 | 2027-01-01T12:57:42Z |
| wshsh3 | Flagged | open | 19 | 6 | 4 | 2027-01-01T14:30:35Z |
| wshsh4 | Flagged | open | 17 | 11 | 2 | 2027-01-01T14:39:54Z |
| wshsh5 | Flagged | open | 16 | 13 | 3 | 2027-01-01T14:41:35Z |
| wshsh6 | Flagged | open | 13 | 21 | 3 | 2027-01-01T14:31:39Z |
| wshsh8 | Flagged | open | 17 | 18 | 1 | 2027-01-01T14:40:45Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 35 | 1 | 0 | 2027-01-01T14:27:01Z |
| CS-ROC-DT043 | Clear | — | 39 | 0 | 0 | 2027-01-01T14:30:25Z |
| CS-RORDMZ-DT218 | Clear | — | 34 | 1 | 0 | 2027-01-01T14:36:20Z |
| CS-RORDMZ-DT238 | Clear | — | 33 | 1 | 0 | 2027-01-01T14:28:30Z |
| CS-RORDMZ-DT240 | Clear | — | 37 | 0 | 0 | 2027-01-01T14:34:42Z |
| CS-RORDMZ-DT242 | Clear | — | 43 | 0 | 0 | 2027-01-01T14:41:10Z |
| CS-RORDMZ-DT244 | Clear | — | 47 | 0 | 0 | 2027-01-01T14:39:55Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164486298744](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298744) | 2027-01-01T10:36:52Z | 5 | success |
| [164486298743](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298743) | 2027-01-01T11:09:51Z | 4 | failure |
| [164555867262](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164555867262) | 2027-01-01T12:56:14Z | 5 | success |
| [164581605274](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605274) | 2027-01-01T14:08:28Z | 5 | success |
| [164581605448](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605448) | 2027-01-01T14:45:05Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164508464652](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164508464652) | 2027-01-01T10:52:49Z | 5 | success |
| [164581605066](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605066) | 2027-01-01T14:08:25Z | 5 | success |
| [164581605438](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605438) | 2027-01-01T14:14:24Z | 5 | success |
| [164581605560](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605560) | 2027-01-01T14:17:45Z | 6 | success |
| [164581605493](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605493) | 2027-01-01T14:38:03Z | 6 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164427336960](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427336960) | 2027-01-01T06:35:06Z | 11 | success |
| [164427337656](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337656) | 2027-01-01T07:07:38Z | 12 | failure |
| [164555867176](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164555867176) | 2027-01-01T13:17:26Z | 12 | failure |
| [164581605350](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605350) | 2027-01-01T14:10:42Z | 12 | success |
| [164581605466](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605466) | 2027-01-01T14:43:10Z | 12 | failure |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164572212474](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164572212474) | 2027-01-01T13:38:43Z | 6 | success |
| [164581605257](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605257) | 2027-01-01T14:04:55Z | 3 | success |
| [164581605311](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605311) | 2027-01-01T14:14:20Z | 6 | success |
| [164581605462](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605462) | 2027-01-01T14:25:23Z | 6 | success |
| [164581605159](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605159) | 2027-01-01T14:30:04Z | 6 | success |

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
| [164486298346](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298346) | 2027-01-01T12:02:00Z | 13 | failure |
| [164581605285](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605285) | 2027-01-01T14:05:59Z | 13 | success |
| [164581605486](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605486) | 2027-01-01T14:22:31Z | 13 | success |
| [164581605626](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605626) | 2027-01-01T14:26:30Z | 12 | success |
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
| [164427337206](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337206) | 2027-01-01T06:16:05Z | 13 | success |
| [164427337655](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337655) | 2027-01-01T06:25:32Z | 13 | success |
| [164427337545](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337545) | 2027-01-01T06:58:40Z | 12 | failure |
| [164581605380](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605380) | 2027-01-01T14:53:51Z | 16 | failure |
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
| [164382018051](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164382018051) | 2027-01-01T04:24:08Z | 5 | failure |
| [164427337296](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337296) | 2027-01-01T08:08:36Z | 10 | failure |
| [164486298742](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298742) | 2027-01-01T10:23:20Z | 9 | success |
| [164486298525](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298525) | 2027-01-01T11:26:03Z | 6 | failure |
| [164581605041](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605041) | 2027-01-01T14:30:35Z | 6 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164427337660](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337660) | 2027-01-01T06:59:19Z | 11 | failure |
| [164486297901](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486297901) | 2027-01-01T11:54:51Z | 11 | failure |
| [164581604999](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581604999) | 2027-01-01T14:00:47Z | 10 | success |
| [164581605436](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605436) | 2027-01-01T14:14:34Z | 11 | success |
| [164581605623](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605623) | 2027-01-01T14:39:54Z | 10 | success |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164427337508](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337508) | 2027-01-01T06:40:29Z | 13 | success |
| [164486298610](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298610) | 2027-01-01T12:23:41Z | 13 | failure |
| [164555868036](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164555868036) | 2027-01-01T13:17:52Z | 14 | failure |
| [164572213533](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164572213533) | 2027-01-01T14:04:01Z | 12 | cancelled |
| [164581605327](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605327) | 2027-01-01T14:41:35Z | 13 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164215899974](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215899974) | 2026-12-31T21:04:35Z | 20 | success |
| [164427337069](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337069) | 2027-01-01T07:09:07Z | 21 | failure |
| [164486298508](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298508) | 2027-01-01T12:09:18Z | 20 | failure |
| [164555867907](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164555867907) | 2027-01-01T13:30:00Z | 21 | cancelled |
| [164581605082](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605082) | 2027-01-01T14:31:39Z | 21 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164486298396](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298396) | 2027-01-01T10:38:50Z | 17 | failure |
| [164508463821](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164508463821) | 2027-01-01T11:01:26Z | 17 | cancelled |
| [164555867064](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164555867064) | 2027-01-01T13:25:49Z | 18 | success |
| [164581605166](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605166) | 2027-01-01T14:06:15Z | 18 | success |
| [164584145649](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164584145649) | 2027-01-01T14:40:45Z | 20 | cancelled |

</details>

[Run 295](https://github.com/auppari81/slow-machine-detector/actions/runs/53198470871) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
