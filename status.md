# Slow test machine status

Generated 2026-12-21T20:37:38Z

**12 flagged** · 7 clear · 7 stale · 1 with insufficient data

**428 distinct checks in 48 h.** Latest completion 2026-12-21T20:26:29Z. This poll removed 0 repeated job IDs and 138 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 20 | 4 | 0 | 2026-12-21T17:32:01Z |
| wshctr-halobox-b13-01 | Flagged | open | 15 | 6 | 1 | 2026-12-21T19:52:22Z |
| wshctr-halobox-b48-05 | Flagged | open | 7 | 11 | 4 | 2026-12-21T18:22:21Z |
| wshsh11 | Flagged | open | 15 | 21 | 1 | 2026-12-21T17:54:18Z |
| wshsh14 | Flagged | open | 12 | 13 | 3 | 2026-12-21T15:49:32Z |
| wshsh16 | Flagged | open | 9 | 12 | 3 | 2026-12-21T14:31:54Z |
| wshsh2 | Flagged | open | 14 | 11 | 4 | 2026-12-21T14:52:35Z |
| wshsh3 | Flagged | open | 12 | 11 | 1 | 2026-12-21T19:22:16Z |
| wshsh4 | Flagged | open | 14 | 11 | 2 | 2026-12-21T19:57:30Z |
| wshsh5 | Flagged | open | 13 | 13 | 4 | 2026-12-21T17:50:21Z |
| wshsh6 | Flagged | open | 10 | 19 | 3 | 2026-12-21T14:32:47Z |
| wshsh8 | Flagged | open | 8 | 17 | 3 | 2026-12-21T14:24:34Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshsh15 | Insufficient data | open | 1 | 8 | 1 | 2026-12-21T17:50:00Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 36 | 0 | 0 | 2026-12-21T19:30:11Z |
| CS-ROC-DT043 | Clear | — | 32 | 1 | 1 | 2026-12-21T19:45:03Z |
| CS-RORDMZ-DT218 | Clear | — | 39 | 1 | 0 | 2026-12-21T17:32:03Z |
| CS-RORDMZ-DT238 | Clear | — | 51 | 0 | 0 | 2026-12-21T20:13:36Z |
| CS-RORDMZ-DT240 | Clear | — | 39 | 1 | 1 | 2026-12-21T14:37:36Z |
| CS-RORDMZ-DT242 | Clear | — | 45 | 1 | 0 | 2026-12-21T20:26:29Z |
| CS-RORDMZ-DT244 | Clear | — | 36 | 1 | 0 | 2026-12-21T14:21:32Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156820592691](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820592691) | 2026-12-21T14:08:57Z | 3 | success |
| [156820593067](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820593067) | 2026-12-21T14:14:30Z | 7 | success |
| [156820592855](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820592855) | 2026-12-21T14:18:20Z | 3 | success |
| [156820593652](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820593652) | 2026-12-21T14:21:51Z | 4 | success |
| [156953079908](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156953079908) | 2026-12-21T17:32:01Z | 8 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156410756443](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156410756443) | 2026-12-20T22:48:18Z | 6 | success |
| [156533341319](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156533341319) | 2026-12-21T04:35:33Z | 6 | success |
| [156587218994](https://github.com/ROCm/TheRock/actions/runs/50726737556/job/156587218994) | 2026-12-21T06:45:26Z | 6 | success |
| [156587219103](https://github.com/ROCm/TheRock/actions/runs/50726737556/job/156587219103) | 2026-12-21T07:05:04Z | 6 | failure |
| [157048355530](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/157048355530) | 2026-12-21T19:52:22Z | 6 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156307576663](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576663) | 2026-12-20T19:27:56Z | 11 | failure |
| [156619041408](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619041408) | 2026-12-21T08:23:42Z | 11 | success |
| [156619041726](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619041726) | 2026-12-21T08:56:05Z | 11 | failure |
| [156820592079](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820592079) | 2026-12-21T15:48:48Z | 11 | failure |
| [156953080622](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156953080622) | 2026-12-21T18:22:21Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156817831604](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156817831604) | 2026-12-21T13:46:16Z | 21 | success |
| [156820592912](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820592912) | 2026-12-21T13:52:28Z | 21 | success |
| [156820592693](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820592693) | 2026-12-21T14:10:40Z | 21 | success |
| [156820593473](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820593473) | 2026-12-21T14:23:15Z | 21 | success |
| [156953080146](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156953080146) | 2026-12-21T17:54:18Z | 22 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156587219638](https://github.com/ROCm/TheRock/actions/runs/50726737556/job/156587219638) | 2026-12-21T07:34:57Z | 12 | failure |
| [156619040718](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619040718) | 2026-12-21T07:55:37Z | 12 | success |
| [156619040944](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619040944) | 2026-12-21T08:04:10Z | 13 | success |
| [156619041568](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619041568) | 2026-12-21T10:07:12Z | 13 | failure |
| [156820592137](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820592137) | 2026-12-21T15:49:32Z | 13 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156660109013](https://github.com/ROCm/TheRock/actions/runs/50726737556/job/156660109013) | 2026-12-21T10:10:36Z | 12 | failure |
| [156705026271](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156705026271) | 2026-12-21T11:18:32Z | 13 | failure |
| [156820591155](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820591155) | 2026-12-21T13:48:59Z | 12 | success |
| [156820592793](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820592793) | 2026-12-21T13:57:21Z | 12 | success |
| [156820592812](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820592812) | 2026-12-21T14:31:54Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156462890579](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156462890579) | 2026-12-21T01:15:41Z | 11 | success |
| [156587219796](https://github.com/ROCm/TheRock/actions/runs/50726737556/job/156587219796) | 2026-12-21T08:00:37Z | 10 | failure |
| [156619041216](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619041216) | 2026-12-21T09:03:54Z | 15 | failure |
| [156820591789](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820591789) | 2026-12-21T14:19:26Z | 11 | failure |
| [156820594340](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820594340) | 2026-12-21T14:52:35Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156820592889](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820592889) | 2026-12-21T13:49:28Z | 10 | success |
| [156820592958](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820592958) | 2026-12-21T13:52:58Z | 11 | success |
| [156820592872](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820592872) | 2026-12-21T14:05:53Z | 11 | success |
| [156820593230](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820593230) | 2026-12-21T14:31:14Z | 11 | success |
| [156953080185](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156953080185) | 2026-12-21T19:22:16Z | 10 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156617793815](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156617793815) | 2026-12-21T07:49:59Z | 10 | success |
| [156619040733](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619040733) | 2026-12-21T08:11:50Z | 11 | success |
| [156619041404](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156619041404) | 2026-12-21T08:25:32Z | 11 | success |
| [156820592164](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820592164) | 2026-12-21T14:49:09Z | 11 | failure |
| [157048354714](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/157048354714) | 2026-12-21T19:57:30Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156705026083](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156705026083) | 2026-12-21T11:11:10Z | 16 | failure |
| [156735555584](https://github.com/ROCm/TheRock/actions/runs/50736782177/job/156735555584) | 2026-12-21T11:55:17Z | 12 | failure |
| [156820592652](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820592652) | 2026-12-21T14:00:17Z | 12 | success |
| [156820592847](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820592847) | 2026-12-21T14:33:24Z | 13 | failure |
| [156953079302](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156953079302) | 2026-12-21T17:50:21Z | 16 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156307576158](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576158) | 2026-12-20T17:37:44Z | 19 | success |
| [156307577275](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307577275) | 2026-12-20T18:58:32Z | 19 | failure |
| [156462891909](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156462891909) | 2026-12-21T03:10:58Z | 19 | failure |
| [156533340307](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156533340307) | 2026-12-21T04:56:09Z | 19 | failure |
| [156820591386](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820591386) | 2026-12-21T14:32:47Z | 20 | success |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156395413187](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156395413187) | 2026-12-20T22:18:23Z | 17 | failure |
| [156587219054](https://github.com/ROCm/TheRock/actions/runs/50726737556/job/156587219054) | 2026-12-21T06:54:23Z | 17 | success |
| [156587219430](https://github.com/ROCm/TheRock/actions/runs/50726737556/job/156587219430) | 2026-12-21T08:58:24Z | 17 | failure |
| [156820591751](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820591751) | 2026-12-21T14:20:14Z | 17 | failure |
| [156820591874](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820591874) | 2026-12-21T14:24:34Z | 17 | success |

</details>

[Run 126](https://github.com/auppari81/slow-machine-detector/actions/runs/50891852112) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
