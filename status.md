# Slow test machine status

Generated 2027-01-02T07:22:52Z

**14 flagged** · 7 clear · 7 stale · 0 with insufficient data

**591 distinct checks in 48 h.** Latest completion 2027-01-02T06:23:12Z. This poll removed 78 repeated job IDs and 341 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 25 | 4 | 0 | 2027-01-01T21:28:16Z |
| wshctr-halobox-b13-01 | Flagged | open | 21 | 5 | 1 | 2027-01-01T18:39:44Z |
| wshctr-halobox-b48-05 | Flagged | open | 17 | 12 | 2 | 2027-01-01T18:46:21Z |
| wshsh1 | Flagged | open | 36 | 6 | 0 | 2027-01-01T23:16:16Z |
| wshsh11 | Flagged | open | 12 | 22 | 3 | 2027-01-01T18:39:13Z |
| wshsh14 | Flagged | open | 23 | 13 | 2 | 2027-01-01T22:03:39Z |
| wshsh15 | Flagged | open | 9 | 8 | 3 | 2027-01-01T07:15:16Z |
| wshsh16 | Flagged | open | 16 | 16 | 5 | 2027-01-02T06:23:12Z |
| wshsh2 | Flagged | open | 16 | 11 | 4 | 2027-01-01T22:38:13Z |
| wshsh3 | Flagged | open | 20 | 6 | 3 | 2027-01-01T19:26:49Z |
| wshsh4 | Flagged | open | 19 | 11 | 1 | 2027-01-01T22:59:50Z |
| wshsh5 | Flagged | open | 16 | 13 | 4 | 2027-01-01T19:27:37Z |
| wshsh6 | Flagged | open | 12 | 21 | 4 | 2027-01-01T21:42:38Z |
| wshsh8 | Flagged | open | 20 | 18 | 2 | 2027-01-01T20:04:41Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 47 | 0 | 0 | 2027-01-01T23:11:49Z |
| CS-ROC-DT043 | Clear | — | 51 | 0 | 0 | 2027-01-01T18:43:06Z |
| CS-RORDMZ-DT218 | Clear | — | 41 | 1 | 0 | 2027-01-01T18:43:40Z |
| CS-RORDMZ-DT238 | Clear | — | 40 | 0 | 0 | 2027-01-01T18:51:25Z |
| CS-RORDMZ-DT240 | Clear | — | 46 | 0 | 0 | 2027-01-01T21:19:20Z |
| CS-RORDMZ-DT242 | Clear | — | 46 | 0 | 0 | 2027-01-01T18:41:27Z |
| CS-RORDMZ-DT244 | Clear | — | 58 | 0 | 0 | 2027-01-01T21:13:32Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164658639670](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658639670) | 2027-01-01T18:12:03Z | 4 | success |
| [164661534322](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534322) | 2027-01-01T18:27:55Z | 5 | success |
| [164661534842](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534842) | 2027-01-01T18:38:53Z | 4 | success |
| [164661534844](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534844) | 2027-01-01T18:48:14Z | 4 | success |
| [164744121462](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164744121462) | 2027-01-01T21:28:16Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164658638684](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658638684) | 2027-01-01T17:49:28Z | 5 | success |
| [164658639417](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658639417) | 2027-01-01T18:09:12Z | 6 | success |
| [164661534385](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534385) | 2027-01-01T18:25:54Z | 5 | failure |
| [164661534789](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534789) | 2027-01-01T18:29:11Z | 5 | success |
| [164661534837](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534837) | 2027-01-01T18:39:44Z | 6 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164581605466](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605466) | 2027-01-01T14:43:10Z | 12 | failure |
| [164658638554](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658638554) | 2027-01-01T17:31:19Z | 11 | success |
| [164658638972](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658638972) | 2027-01-01T17:59:13Z | 11 | success |
| [164661534100](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534100) | 2027-01-01T18:33:09Z | 12 | failure |
| [164661534777](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534777) | 2027-01-01T18:46:21Z | 12 | success |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164658639378](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658639378) | 2027-01-01T18:07:12Z | 6 | success |
| [164661534398](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534398) | 2027-01-01T18:19:14Z | 6 | success |
| [164661534597](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534597) | 2027-01-01T18:27:29Z | 6 | success |
| [164661534960](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534960) | 2027-01-01T18:53:17Z | 6 | success |
| [164787474980](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164787474980) | 2027-01-01T23:16:16Z | 7 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164486298627](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298627) | 2027-01-01T11:11:45Z | 22 | failure |
| [164529388153](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164529388153) | 2027-01-01T12:10:07Z | 22 | cancelled |
| [164544720297](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164544720297) | 2027-01-01T12:19:51Z | 23 | cancelled |
| [164658638433](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658638433) | 2027-01-01T17:58:39Z | 22 | failure |
| [164661534188](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534188) | 2027-01-01T18:39:13Z | 22 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164597455280](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164597455280) | 2027-01-01T15:15:55Z | 12 | failure |
| [164658638726](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658638726) | 2027-01-01T18:27:24Z | 13 | failure |
| [164661534808](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534808) | 2027-01-01T18:35:59Z | 13 | success |
| [164661534920](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534920) | 2027-01-01T18:49:08Z | 13 | success |
| [164744121141](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164744121141) | 2027-01-01T22:03:39Z | 13 | cancelled |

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
| [164581605380](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605380) | 2027-01-01T14:53:51Z | 16 | failure |
| [164616890877](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164616890877) | 2027-01-01T16:09:29Z | 13 | failure |
| [164658638323](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658638323) | 2027-01-01T17:57:23Z | 17 | failure |
| [164658639179](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658639179) | 2027-01-01T19:00:43Z | 13 | failure |
| [164924719022](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164924719022) | 2027-01-02T06:23:12Z | 17 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164427337596](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337596) | 2027-01-01T08:19:15Z | 11 | failure |
| [164486298292](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298292) | 2027-01-01T11:59:30Z | 11 | failure |
| [164555868515](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164555868515) | 2027-01-01T12:57:42Z | 11 | success |
| [164658639540](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658639540) | 2027-01-01T18:42:42Z | 11 | failure |
| [164765569879](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164765569879) | 2027-01-01T22:38:13Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164486298742](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298742) | 2027-01-01T10:23:20Z | 9 | success |
| [164486298525](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298525) | 2027-01-01T11:26:03Z | 6 | failure |
| [164581605041](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605041) | 2027-01-01T14:30:35Z | 6 | failure |
| [164658638520](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658638520) | 2027-01-01T18:24:06Z | 6 | success |
| [164661534566](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534566) | 2027-01-01T19:26:49Z | 5 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164581605623](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605623) | 2027-01-01T14:39:54Z | 10 | success |
| [164658638290](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658638290) | 2027-01-01T17:40:34Z | 11 | success |
| [164661533609](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661533609) | 2027-01-01T17:49:42Z | 11 | success |
| [164658639391](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658639391) | 2027-01-01T19:52:43Z | 11 | failure |
| [164765569469](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164765569469) | 2027-01-01T22:59:50Z | 11 | cancelled |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164486298610](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298610) | 2027-01-01T12:23:41Z | 13 | failure |
| [164555868036](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164555868036) | 2027-01-01T13:17:52Z | 14 | failure |
| [164572213533](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164572213533) | 2027-01-01T14:04:01Z | 12 | cancelled |
| [164581605327](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605327) | 2027-01-01T14:41:35Z | 13 | failure |
| [164658638464](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658638464) | 2027-01-01T19:27:37Z | 14 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164486298508](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164486298508) | 2027-01-01T12:09:18Z | 20 | failure |
| [164555867907](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164555867907) | 2027-01-01T13:30:00Z | 21 | cancelled |
| [164581605082](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605082) | 2027-01-01T14:31:39Z | 21 | failure |
| [164658638523](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658638523) | 2027-01-01T19:28:29Z | 21 | failure |
| [164744121523](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164744121523) | 2027-01-01T21:42:38Z | 20 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164658638611](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658638611) | 2027-01-01T17:32:30Z | 18 | success |
| [164658638993](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658638993) | 2027-01-01T17:37:07Z | 19 | success |
| [164658639139](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658639139) | 2027-01-01T17:42:09Z | 17 | success |
| [164661533764](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661533764) | 2027-01-01T18:00:47Z | 18 | failure |
| [164661534238](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534238) | 2027-01-01T20:04:41Z | 18 | failure |

</details>

[Run 301](https://github.com/auppari81/slow-machine-detector/actions/runs/53263121320) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
