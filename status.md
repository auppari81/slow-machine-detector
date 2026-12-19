# Slow test machine status

Generated 2026-12-19T19:59:34Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**546 distinct checks in 48 h.** Latest completion 2026-12-19T18:04:19Z. This poll removed 60 repeated job IDs and 162 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 17 | 4 | 1 | 2026-12-19T08:57:40Z |
| wshctr-halobox-b13-01 | Flagged | open | 18 | 6 | 1 | 2026-12-19T14:04:32Z |
| wshctr-halobox-b48-05 | Flagged | open | 12 | 11 | 3 | 2026-12-19T14:17:17Z |
| wshsh11 | Flagged | open | 18 | 21 | 4 | 2026-12-19T17:35:54Z |
| wshsh14 | Flagged | open | 17 | 12 | 3 | 2026-12-19T16:24:17Z |
| wshsh15 | Flagged | open | 23 | 8 | 3 | 2026-12-19T08:36:43Z |
| wshsh16 | Flagged | open | 18 | 12 | 4 | 2026-12-19T15:47:59Z |
| wshsh2 | Flagged | open | 18 | 10 | 0 | 2026-12-19T09:55:02Z |
| wshsh3 | Flagged | open | 20 | 11 | 4 | 2026-12-19T16:53:52Z |
| wshsh4 | Flagged | open | 21 | 11 | 3 | 2026-12-19T18:04:19Z |
| wshsh5 | Flagged | open | 16 | 12 | 4 | 2026-12-19T14:22:14Z |
| wshsh6 | Flagged | open | 19 | 20 | 4 | 2026-12-19T14:19:24Z |
| wshsh8 | Flagged | open | 18 | 17 | 2 | 2026-12-19T14:48:37Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 47 | 0 | 0 | 2026-12-19T16:04:21Z |
| CS-ROC-DT043 | Clear | — | 33 | 1 | 0 | 2026-12-19T08:20:41Z |
| CS-RORDMZ-DT218 | Clear | — | 38 | 1 | 0 | 2026-12-19T14:05:41Z |
| CS-RORDMZ-DT238 | Clear | — | 39 | 0 | 0 | 2026-12-19T15:54:57Z |
| CS-RORDMZ-DT240 | Clear | — | 51 | 1 | 1 | 2026-12-19T13:53:23Z |
| CS-RORDMZ-DT242 | Clear | — | 53 | 0 | 0 | 2026-12-19T15:54:23Z |
| CS-RORDMZ-DT244 | Clear | — | 50 | 1 | 0 | 2026-12-19T13:52:51Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155369073936](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369073936) | 2026-12-18T19:41:20Z | 3 | success |
| [155581364335](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364335) | 2026-12-19T01:27:39Z | 4 | success |
| [155660980193](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155660980193) | 2026-12-19T05:33:43Z | 4 | success |
| [155698184281](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184281) | 2026-12-19T08:08:28Z | 4 | success |
| [155702052411](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155702052411) | 2026-12-19T08:57:40Z | 7 | failure |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155581364615](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364615) | 2026-12-19T01:23:20Z | 5 | success |
| [155581364350](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364350) | 2026-12-19T01:26:11Z | 6 | success |
| [155660980329](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155660980329) | 2026-12-19T05:43:35Z | 5 | success |
| [155698184579](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184579) | 2026-12-19T09:04:39Z | 6 | failure |
| [155804506773](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155804506773) | 2026-12-19T14:04:32Z | 6 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155344984263](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984263) | 2026-12-18T20:39:13Z | 11 | failure |
| [155581364064](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364064) | 2026-12-19T01:22:34Z | 11 | success |
| [155581364553](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364553) | 2026-12-19T01:31:41Z | 11 | success |
| [155698184402](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184402) | 2026-12-19T08:34:52Z | 12 | failure |
| [155804507307](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155804507307) | 2026-12-19T14:17:17Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155581364311](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364311) | 2026-12-19T01:35:35Z | 21 | success |
| [155660980323](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155660980323) | 2026-12-19T05:57:52Z | 21 | failure |
| [155698184359](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184359) | 2026-12-19T08:06:56Z | 22 | failure |
| [155702052310](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155702052310) | 2026-12-19T08:41:33Z | 21 | failure |
| [155865748252](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155865748252) | 2026-12-19T17:35:54Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155660980336](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155660980336) | 2026-12-19T05:57:09Z | 12 | failure |
| [155698184203](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184203) | 2026-12-19T07:38:05Z | 12 | success |
| [155698184570](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184570) | 2026-12-19T08:11:10Z | 12 | failure |
| [155698184784](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184784) | 2026-12-19T08:41:55Z | 13 | success |
| [155843310944](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155843310944) | 2026-12-19T16:24:17Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155581364135](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364135) | 2026-12-19T01:21:22Z | 7 | success |
| [155581364624](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364624) | 2026-12-19T01:26:36Z | 8 | success |
| [155620522542](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155620522542) | 2026-12-19T03:44:32Z | 8 | failure |
| [155660980252](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155660980252) | 2026-12-19T05:57:06Z | 8 | failure |
| [155698184439](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184439) | 2026-12-19T08:36:43Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155369074422](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074422) | 2026-12-18T19:49:14Z | 12 | failure |
| [155581364272](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364272) | 2026-12-19T01:26:28Z | 12 | success |
| [155660980313](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155660980313) | 2026-12-19T07:26:45Z | 13 | failure |
| [155698184312](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184312) | 2026-12-19T09:35:28Z | 12 | failure |
| [155804507613](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155804507613) | 2026-12-19T15:47:59Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155620521838](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155620521838) | 2026-12-19T05:13:05Z | 10 | success |
| [155698184305](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184305) | 2026-12-19T07:37:39Z | 15 | success |
| [155698184673](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184673) | 2026-12-19T07:50:52Z | 11 | success |
| [155698184469](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184469) | 2026-12-19T07:53:51Z | 10 | success |
| [155698184610](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184610) | 2026-12-19T09:55:02Z | 10 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155660979810](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155660979810) | 2026-12-19T06:01:41Z | 11 | failure |
| [155698184331](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184331) | 2026-12-19T08:06:30Z | 11 | failure |
| [155698184743](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184743) | 2026-12-19T08:39:30Z | 11 | failure |
| [155804427312](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155804427312) | 2026-12-19T14:08:22Z | 10 | success |
| [155843312025](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155843312025) | 2026-12-19T16:53:52Z | 11 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155620522068](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155620522068) | 2026-12-19T03:44:22Z | 10 | failure |
| [155660980391](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155660980391) | 2026-12-19T06:26:52Z | 11 | failure |
| [155698184639](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184639) | 2026-12-19T08:03:30Z | 10 | success |
| [155698184815](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184815) | 2026-12-19T08:35:50Z | 11 | success |
| [155865748299](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155865748299) | 2026-12-19T18:04:19Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155581364720](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364720) | 2026-12-19T01:55:51Z | 12 | failure |
| [155698184414](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184414) | 2026-12-19T08:10:14Z | 12 | failure |
| [155698184839](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184839) | 2026-12-19T08:14:29Z | 12 | success |
| [155698184809](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184809) | 2026-12-19T08:47:37Z | 12 | failure |
| [155804506791](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155804506791) | 2026-12-19T14:22:14Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155369074871](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074871) | 2026-12-18T19:25:40Z | 20 | success |
| [155620521633](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155620521633) | 2026-12-19T03:45:26Z | 20 | failure |
| [155698184380](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184380) | 2026-12-19T08:07:01Z | 23 | failure |
| [155702052220](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155702052220) | 2026-12-19T08:42:07Z | 19 | failure |
| [155804507163](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155804507163) | 2026-12-19T14:19:24Z | 21 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155660980293](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155660980293) | 2026-12-19T05:57:23Z | 16 | failure |
| [155698184616](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184616) | 2026-12-19T07:46:56Z | 17 | success |
| [155698184595](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184595) | 2026-12-19T07:58:26Z | 17 | success |
| [155698184694](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184694) | 2026-12-19T08:14:56Z | 17 | success |
| [155804507184](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155804507184) | 2026-12-19T14:48:37Z | 17 | failure |

</details>

[Run 94](https://github.com/auppari81/slow-machine-detector/actions/runs/50526245867) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
