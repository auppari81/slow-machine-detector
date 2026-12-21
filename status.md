# Slow test machine status

Generated 2026-12-21T14:40:49Z

**12 flagged** · 7 clear · 8 stale · 0 with insufficient data

**415 distinct checks in 48 h.** Latest completion 2026-12-21T12:29:03Z. This poll removed 51 repeated job IDs and 143 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 18 | 4 | 0 | 2026-12-21T08:53:02Z |
| wshctr-halobox-b13-01 | Flagged | open | 18 | 6 | 1 | 2026-12-21T04:35:33Z |
| wshctr-halobox-b48-05 | Flagged | open | 7 | 11 | 4 | 2026-12-21T08:56:05Z |
| wshsh11 | Flagged | open | 11 | 21 | 2 | 2026-12-21T11:56:18Z |
| wshsh14 | Flagged | open | 14 | 13 | 2 | 2026-12-21T10:07:12Z |
| wshsh16 | Flagged | open | 8 | 12 | 4 | 2026-12-21T11:18:32Z |
| wshsh2 | Flagged | open | 12 | 11 | 3 | 2026-12-21T09:03:54Z |
| wshsh3 | Flagged | open | 10 | 11 | 4 | 2026-12-21T08:52:40Z |
| wshsh4 | Flagged | open | 14 | 11 | 1 | 2026-12-21T08:25:32Z |
| wshsh5 | Flagged | open | 13 | 12 | 5 | 2026-12-21T11:55:17Z |
| wshsh6 | Flagged | open | 14 | 19 | 4 | 2026-12-21T04:56:09Z |
| wshsh8 | Flagged | open | 6 | 17 | 4 | 2026-12-20T22:18:23Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshsh15 | Stale | open | 0 | 8 | 3 | 2026-12-19T08:36:43Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 37 | 1 | 0 | 2026-12-21T11:12:01Z |
| CS-ROC-DT043 | Clear | — | 26 | 1 | 1 | 2026-12-21T08:22:52Z |
| CS-RORDMZ-DT218 | Clear | — | 43 | 0 | 0 | 2026-12-21T12:28:52Z |
| CS-RORDMZ-DT238 | Clear | — | 48 | 0 | 0 | 2026-12-21T10:35:54Z |
| CS-RORDMZ-DT240 | Clear | — | 41 | 1 | 0 | 2026-12-21T08:26:05Z |
| CS-RORDMZ-DT242 | Clear | — | 39 | 1 | 0 | 2026-12-21T12:29:03Z |
| CS-RORDMZ-DT244 | Clear | — | 36 | 1 | 0 | 2026-12-21T11:03:32Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156313006616](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006616) | 2026-12-20T18:45:47Z | 4 | success |
| [156313006835](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006835) | 2026-12-20T18:59:50Z | 4 | success |
| [156371935258](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156371935258) | 2026-12-20T20:43:50Z | 4 | success |
| [156619040969](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619040969) | 2026-12-21T08:04:21Z | 3 | success |
| [156619040735](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619040735) | 2026-12-21T08:53:02Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156307576470](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576470) | 2026-12-20T17:24:18Z | 5 | success |
| [156307576745](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576745) | 2026-12-20T18:56:28Z | 6 | failure |
| [156395413139](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156395413139) | 2026-12-20T22:10:32Z | 5 | success |
| [156410756443](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156410756443) | 2026-12-20T22:48:18Z | 6 | success |
| [156533341319](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156533341319) | 2026-12-21T04:35:33Z | 6 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155899300786](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899300786) | 2026-12-19T20:49:12Z | 11 | failure |
| [156164149224](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164149224) | 2026-12-20T11:26:17Z | 11 | failure |
| [156307576663](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576663) | 2026-12-20T19:27:56Z | 11 | failure |
| [156619041408](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619041408) | 2026-12-21T08:23:42Z | 11 | success |
| [156619041726](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619041726) | 2026-12-21T08:56:05Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156313006901](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006901) | 2026-12-20T20:29:43Z | 21 | cancelled |
| [156462891793](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156462891793) | 2026-12-21T01:41:14Z | 21 | failure |
| [156619040697](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619040697) | 2026-12-21T08:03:08Z | 21 | success |
| [156619041456](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619041456) | 2026-12-21T08:50:16Z | 22 | success |
| [156735555544](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156735555544) | 2026-12-21T11:56:18Z | 22 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156313006113](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006113) | 2026-12-20T19:03:45Z | 13 | failure |
| [156371935701](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156371935701) | 2026-12-20T21:40:27Z | 12 | cancelled |
| [156619040718](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619040718) | 2026-12-21T07:55:37Z | 12 | success |
| [156619040944](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619040944) | 2026-12-21T08:04:10Z | 13 | success |
| [156619041568](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619041568) | 2026-12-21T10:07:12Z | 13 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155985881943](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155985881943) | 2026-12-19T23:53:21Z | 12 | failure |
| [156164149177](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164149177) | 2026-12-20T11:28:45Z | 12 | failure |
| [156307576224](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576224) | 2026-12-20T19:08:22Z | 12 | success |
| [156371935498](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156371935498) | 2026-12-20T21:36:43Z | 12 | failure |
| [156705026271](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156705026271) | 2026-12-21T11:18:32Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156313006527](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006527) | 2026-12-20T18:54:00Z | 12 | failure |
| [156371935161](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156371935161) | 2026-12-20T21:10:58Z | 11 | failure |
| [156395413499](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156395413499) | 2026-12-20T22:28:02Z | 11 | cancelled |
| [156462890579](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156462890579) | 2026-12-21T01:15:41Z | 11 | success |
| [156619041216](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619041216) | 2026-12-21T09:03:54Z | 15 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156164148505](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164148505) | 2026-12-20T11:08:12Z | 11 | failure |
| [156307576196](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576196) | 2026-12-20T18:32:54Z | 11 | failure |
| [156313006704](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006704) | 2026-12-20T18:37:01Z | 12 | success |
| [156313006682](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006682) | 2026-12-20T19:42:39Z | 12 | failure |
| [156619040838](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619040838) | 2026-12-21T08:52:40Z | 11 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156371935052](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156371935052) | 2026-12-20T20:57:52Z | 10 | success |
| [156462890009](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156462890009) | 2026-12-21T01:39:38Z | 11 | failure |
| [156617793815](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156617793815) | 2026-12-21T07:49:59Z | 10 | success |
| [156619040733](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619040733) | 2026-12-21T08:11:50Z | 11 | success |
| [156619041404](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619041404) | 2026-12-21T08:25:32Z | 11 | success |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156533340704](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156533340704) | 2026-12-21T04:54:06Z | 16 | failure |
| [156619040660](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619040660) | 2026-12-21T08:23:13Z | 12 | failure |
| [156619041724](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619041724) | 2026-12-21T08:56:26Z | 11 | failure |
| [156705026083](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156705026083) | 2026-12-21T11:11:10Z | 16 | failure |
| [156735555584](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156735555584) | 2026-12-21T11:55:17Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156164148877](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164148877) | 2026-12-20T12:50:38Z | 20 | failure |
| [156307576158](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576158) | 2026-12-20T17:37:44Z | 19 | success |
| [156307577275](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307577275) | 2026-12-20T18:58:32Z | 19 | failure |
| [156462891909](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156462891909) | 2026-12-21T03:10:58Z | 19 | failure |
| [156533340307](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156533340307) | 2026-12-21T04:56:09Z | 19 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155887586225](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586225) | 2026-12-19T20:11:26Z | 16 | failure |
| [155985882143](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155985882143) | 2026-12-20T01:24:14Z | 17 | failure |
| [156307576400](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576400) | 2026-12-20T17:24:59Z | 19 | success |
| [156307576664](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576664) | 2026-12-20T19:29:12Z | 17 | failure |
| [156395413187](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156395413187) | 2026-12-20T22:18:23Z | 17 | failure |

</details>

[Run 122](https://github.com/auppari81/slow-machine-detector/actions/runs/50822240333) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
