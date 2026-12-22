# Slow test machine status

Generated 2026-12-22T08:52:13Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**679 distinct checks in 48 h.** Latest completion 2026-12-22T07:18:08Z. This poll removed 70 repeated job IDs and 233 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 30 | 3 | 0 | 2026-12-22T05:46:48Z |
| wshctr-halobox-b13-01 | Flagged | open | 20 | 5 | 0 | 2026-12-22T03:41:07Z |
| wshctr-halobox-b48-05 | Flagged | open | 12 | 11 | 2 | 2026-12-22T02:57:34Z |
| wshsh11 | Flagged | open | 19 | 21 | 3 | 2026-12-22T05:08:31Z |
| wshsh14 | Flagged | open | 19 | 13 | 3 | 2026-12-22T02:54:42Z |
| wshsh15 | Flagged | open | 13 | 7 | 4 | 2026-12-22T07:06:41Z |
| wshsh16 | Flagged | open | 17 | 12 | 3 | 2026-12-22T01:14:19Z |
| wshsh2 | Flagged | open | 21 | 10 | 3 | 2026-12-22T00:34:37Z |
| wshsh3 | Flagged | open | 19 | 11 | 3 | 2026-12-22T02:54:28Z |
| wshsh4 | Flagged | open | 21 | 10 | 3 | 2026-12-22T04:13:02Z |
| wshsh5 | Flagged | open | 21 | 12 | 4 | 2026-12-22T01:55:22Z |
| wshsh6 | Flagged | open | 19 | 20 | 3 | 2026-12-22T06:00:39Z |
| wshsh8 | Flagged | open | 17 | 17 | 1 | 2026-12-22T02:55:10Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 58 | 0 | 0 | 2026-12-22T02:38:34Z |
| CS-ROC-DT043 | Clear | — | 57 | 1 | 3 | 2026-12-22T06:41:13Z |
| CS-RORDMZ-DT218 | Clear | — | 56 | 1 | 0 | 2026-12-22T02:35:05Z |
| CS-RORDMZ-DT238 | Clear | — | 69 | 1 | 0 | 2026-12-22T00:27:48Z |
| CS-RORDMZ-DT240 | Clear | — | 64 | 1 | 0 | 2026-12-22T03:39:22Z |
| CS-RORDMZ-DT242 | Clear | — | 64 | 0 | 0 | 2026-12-22T00:22:45Z |
| CS-RORDMZ-DT244 | Clear | — | 63 | 0 | 0 | 2026-12-22T07:18:08Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157082622745](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622745) | 2026-12-21T20:53:03Z | 3 | success |
| [157215265216](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265216) | 2026-12-22T00:07:45Z | 3 | success |
| [157215265734](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265734) | 2026-12-22T00:37:04Z | 3 | success |
| [157296713097](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157296713097) | 2026-12-22T02:29:42Z | 3 | success |
| [157380688832](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157380688832) | 2026-12-22T05:46:48Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157082623116](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082623116) | 2026-12-21T20:30:18Z | 5 | success |
| [157082622878](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622878) | 2026-12-21T20:50:09Z | 5 | success |
| [157215264708](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215264708) | 2026-12-22T00:00:45Z | 5 | success |
| [157215265568](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265568) | 2026-12-22T00:21:39Z | 5 | success |
| [157333914610](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157333914610) | 2026-12-22T03:41:07Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156953080622](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156953080622) | 2026-12-21T18:22:21Z | 11 | failure |
| [157103270290](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157103270290) | 2026-12-21T22:17:43Z | 11 | success |
| [157215264849](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215264849) | 2026-12-22T00:17:30Z | 11 | success |
| [157215265585](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265585) | 2026-12-22T00:22:24Z | 11 | success |
| [157296715959](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157296715959) | 2026-12-22T02:57:34Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156938236624](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938236624) | 2026-12-21T17:19:10Z | 21 | failure |
| [156953080146](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156953080146) | 2026-12-21T17:54:18Z | 22 | failure |
| [156969397000](https://github.com/ROCm/TheRock/actions/runs/50840806074/job/156969397000) | 2026-12-21T18:13:44Z | 21 | success |
| [157215265266](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265266) | 2026-12-22T00:22:58Z | 22 | failure |
| [157333915558](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157333915558) | 2026-12-22T05:08:31Z | 21 | cancelled |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157082622617](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622617) | 2026-12-21T20:49:59Z | 13 | failure |
| [157213466599](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157213466599) | 2026-12-21T23:48:04Z | 13 | success |
| [157215265328](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265328) | 2026-12-22T00:02:36Z | 13 | success |
| [157215265341](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265341) | 2026-12-22T00:35:34Z | 12 | failure |
| [157296713000](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157296713000) | 2026-12-22T02:54:42Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157215265248](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265248) | 2026-12-22T00:21:24Z | 7 | failure |
| [157215265591](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265591) | 2026-12-22T00:48:27Z | 7 | success |
| [157296716005](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157296716005) | 2026-12-22T02:54:29Z | 7 | failure |
| [157333916239](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157333916239) | 2026-12-22T04:08:29Z | 7 | failure |
| [157420982674](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157420982674) | 2026-12-22T07:06:41Z | 7 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157082622433](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622433) | 2026-12-21T20:53:14Z | 12 | failure |
| [157164016747](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157164016747) | 2026-12-21T22:56:41Z | 12 | failure |
| [157215265323](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265323) | 2026-12-22T00:04:35Z | 12 | success |
| [157215265630](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265630) | 2026-12-22T00:11:24Z | 13 | success |
| [157215265845](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265845) | 2026-12-22T01:14:19Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156969393127](https://github.com/ROCm/TheRock/actions/runs/50840806074/job/156969393127) | 2026-12-21T18:26:33Z | 10 | failure |
| [157082623472](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082623472) | 2026-12-21T22:36:34Z | 11 | cancelled |
| [157187604336](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157187604336) | 2026-12-21T23:35:13Z | 11 | failure |
| [157215265218](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265218) | 2026-12-22T00:01:18Z | 10 | success |
| [157215265481](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265481) | 2026-12-22T00:34:37Z | 10 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157059061170](https://github.com/ROCm/TheRock/actions/runs/50840806074/job/157059061170) | 2026-12-21T19:57:39Z | 11 | success |
| [157082622108](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622108) | 2026-12-21T20:20:55Z | 11 | success |
| [157082622649](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622649) | 2026-12-21T20:53:42Z | 11 | failure |
| [157215265435](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265435) | 2026-12-22T00:21:17Z | 11 | failure |
| [157296712179](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157296712179) | 2026-12-22T02:54:28Z | 11 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157082623601](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082623601) | 2026-12-21T20:45:53Z | 10 | success |
| [157103268397](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157103268397) | 2026-12-21T21:22:55Z | 10 | failure |
| [157215264961](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215264961) | 2026-12-21T23:51:31Z | 10 | success |
| [157215265487](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265487) | 2026-12-22T01:54:14Z | 11 | failure |
| [157333914241](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157333914241) | 2026-12-22T04:13:02Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156969397109](https://github.com/ROCm/TheRock/actions/runs/50840806074/job/156969397109) | 2026-12-21T18:32:23Z | 12 | failure |
| [157103268357](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157103268357) | 2026-12-21T21:23:06Z | 12 | failure |
| [157187604397](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157187604397) | 2026-12-21T23:35:16Z | 11 | failure |
| [157215264604](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215264604) | 2026-12-21T23:52:09Z | 12 | success |
| [157215265482](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265482) | 2026-12-22T01:55:22Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157082623439](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082623439) | 2026-12-21T20:49:29Z | 19 | success |
| [157164016690](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157164016690) | 2026-12-21T22:57:43Z | 20 | failure |
| [157208788010](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157208788010) | 2026-12-22T00:11:56Z | 23 | failure |
| [157215265847](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265847) | 2026-12-22T00:46:13Z | 19 | failure |
| [157380687387](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157380687387) | 2026-12-22T06:00:39Z | 20 | cancelled |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157215265278](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265278) | 2026-12-22T00:01:19Z | 17 | success |
| [157215265578](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265578) | 2026-12-22T00:06:31Z | 20 | success |
| [157215265668](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265668) | 2026-12-22T00:18:01Z | 17 | success |
| [157215265776](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265776) | 2026-12-22T00:49:21Z | 17 | success |
| [157296715342](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157296715342) | 2026-12-22T02:55:10Z | 17 | failure |

</details>

[Run 134](https://github.com/auppari81/slow-machine-detector/actions/runs/51011020173) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
