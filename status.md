# Slow test machine status

Generated 2026-12-22T00:57:35Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**616 distinct checks in 48 h.** Latest completion 2026-12-22T00:11:56Z. This poll removed 66 repeated job IDs and 453 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 26 | 3 | 0 | 2026-12-21T20:53:03Z |
| wshctr-halobox-b13-01 | Flagged | open | 17 | 6 | 1 | 2026-12-21T20:50:09Z |
| wshctr-halobox-b48-05 | Flagged | open | 9 | 11 | 2 | 2026-12-21T22:17:43Z |
| wshsh11 | Flagged | open | 18 | 21 | 2 | 2026-12-21T18:13:44Z |
| wshsh14 | Flagged | open | 16 | 13 | 3 | 2026-12-21T20:49:59Z |
| wshsh15 | Flagged | open | 8 | 7 | 1 | 2026-12-21T21:22:58Z |
| wshsh16 | Flagged | open | 14 | 12 | 4 | 2026-12-21T22:56:41Z |
| wshsh2 | Flagged | open | 19 | 11 | 2 | 2026-12-21T23:35:13Z |
| wshsh3 | Flagged | open | 17 | 11 | 3 | 2026-12-21T20:53:42Z |
| wshsh4 | Flagged | open | 20 | 11 | 1 | 2026-12-21T21:22:55Z |
| wshsh5 | Flagged | open | 19 | 12 | 4 | 2026-12-21T23:35:16Z |
| wshsh6 | Flagged | open | 17 | 20 | 3 | 2026-12-22T00:11:56Z |
| wshsh8 | Flagged | open | 13 | 17 | 3 | 2026-12-21T21:00:32Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 55 | 1 | 0 | 2026-12-21T21:08:08Z |
| CS-ROC-DT043 | Clear | — | 48 | 1 | 0 | 2026-12-21T21:04:32Z |
| CS-RORDMZ-DT218 | Clear | — | 53 | 0 | 0 | 2026-12-21T21:01:21Z |
| CS-RORDMZ-DT238 | Clear | — | 67 | 1 | 0 | 2026-12-21T20:50:11Z |
| CS-RORDMZ-DT240 | Clear | — | 60 | 1 | 0 | 2026-12-21T22:31:45Z |
| CS-RORDMZ-DT242 | Clear | — | 63 | 1 | 0 | 2026-12-21T23:40:11Z |
| CS-RORDMZ-DT244 | Clear | — | 57 | 1 | 0 | 2026-12-21T20:58:03Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156938237443](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938237443) | 2026-12-21T17:18:52Z | 3 | success |
| [156953079908](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156953079908) | 2026-12-21T17:32:01Z | 8 | success |
| [156969395560](https://github.com/ROCm/TheRock/actions/runs/50840806074/job/156969395560) | 2026-12-21T18:22:16Z | 3 | success |
| [157059060191](https://github.com/ROCm/TheRock/actions/runs/50840806074/job/157059060191) | 2026-12-21T19:50:15Z | 3 | success |
| [157082622745](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622745) | 2026-12-21T20:53:03Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156587219103](https://github.com/ROCm/TheRock/actions/runs/50726737556/job/156587219103) | 2026-12-21T07:05:04Z | 6 | failure |
| [157048355530](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/157048355530) | 2026-12-21T19:52:22Z | 6 | success |
| [157082622373](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622373) | 2026-12-21T20:27:50Z | 6 | success |
| [157082623116](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082623116) | 2026-12-21T20:30:18Z | 5 | success |
| [157082622878](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622878) | 2026-12-21T20:50:09Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156820592079](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820592079) | 2026-12-21T15:48:48Z | 11 | failure |
| [156938235629](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938235629) | 2026-12-21T16:59:43Z | 11 | success |
| [156938236438](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938236438) | 2026-12-21T17:13:13Z | 11 | success |
| [156953080622](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156953080622) | 2026-12-21T18:22:21Z | 11 | failure |
| [157103270290](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157103270290) | 2026-12-21T22:17:43Z | 11 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156820593473](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156820593473) | 2026-12-21T14:23:15Z | 21 | success |
| [156938235974](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938235974) | 2026-12-21T16:44:32Z | 21 | success |
| [156938236624](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938236624) | 2026-12-21T17:19:10Z | 21 | failure |
| [156953080146](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156953080146) | 2026-12-21T17:54:18Z | 22 | failure |
| [156969397000](https://github.com/ROCm/TheRock/actions/runs/50840806074/job/156969397000) | 2026-12-21T18:13:44Z | 21 | success |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156938235420](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938235420) | 2026-12-21T16:47:06Z | 16 | success |
| [156938236874](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938236874) | 2026-12-21T16:51:43Z | 13 | success |
| [156938236956](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938236956) | 2026-12-21T18:55:01Z | 13 | failure |
| [157060139231](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157060139231) | 2026-12-21T20:16:07Z | 13 | failure |
| [157082622617](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622617) | 2026-12-21T20:49:59Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156969396896](https://github.com/ROCm/TheRock/actions/runs/50840806074/job/156969396896) | 2026-12-21T18:19:00Z | 8 | success |
| [157060140167](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157060140167) | 2026-12-21T20:21:52Z | 7 | cancelled |
| [157082622738](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622738) | 2026-12-21T20:29:31Z | 8 | success |
| [157082623500](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082623500) | 2026-12-21T20:46:57Z | 7 | success |
| [157103268580](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157103268580) | 2026-12-21T21:22:58Z | 7 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156938236177](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938236177) | 2026-12-21T17:09:06Z | 12 | success |
| [156938237056](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938237056) | 2026-12-21T19:12:12Z | 12 | failure |
| [157060140033](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157060140033) | 2026-12-21T20:19:36Z | 12 | failure |
| [157082622433](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622433) | 2026-12-21T20:53:14Z | 12 | failure |
| [157164016747](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157164016747) | 2026-12-21T22:56:41Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156938235458](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938235458) | 2026-12-21T17:08:11Z | 11 | success |
| [156938237204](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938237204) | 2026-12-21T17:23:25Z | 11 | success |
| [156969393127](https://github.com/ROCm/TheRock/actions/runs/50840806074/job/156969393127) | 2026-12-21T18:26:33Z | 10 | failure |
| [157082623472](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082623472) | 2026-12-21T22:36:34Z | 11 | cancelled |
| [157187604336](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157187604336) | 2026-12-21T23:35:13Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156938236580](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938236580) | 2026-12-21T17:18:04Z | 11 | failure |
| [156953080185](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156953080185) | 2026-12-21T19:22:16Z | 10 | failure |
| [157059061170](https://github.com/ROCm/TheRock/actions/runs/50840806074/job/157059061170) | 2026-12-21T19:57:39Z | 11 | success |
| [157082622108](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622108) | 2026-12-21T20:20:55Z | 11 | success |
| [157082622649](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622649) | 2026-12-21T20:53:42Z | 11 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157082622232](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622232) | 2026-12-21T20:31:06Z | 11 | success |
| [157082623415](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082623415) | 2026-12-21T20:34:53Z | 11 | success |
| [157082623476](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082623476) | 2026-12-21T20:42:50Z | 11 | success |
| [157082623601](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082623601) | 2026-12-21T20:45:53Z | 10 | success |
| [157103268397](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157103268397) | 2026-12-21T21:22:55Z | 10 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156953079302](https://github.com/ROCm/TheRock/actions/runs/50801739484/job/156953079302) | 2026-12-21T17:50:21Z | 16 | failure |
| [156969397023](https://github.com/ROCm/TheRock/actions/runs/50840806074/job/156969397023) | 2026-12-21T17:59:13Z | 12 | success |
| [156969397109](https://github.com/ROCm/TheRock/actions/runs/50840806074/job/156969397109) | 2026-12-21T18:32:23Z | 12 | failure |
| [157103268357](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157103268357) | 2026-12-21T21:23:06Z | 12 | failure |
| [157187604397](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157187604397) | 2026-12-21T23:35:16Z | 11 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157060139275](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157060139275) | 2026-12-21T20:17:22Z | 20 | failure |
| [157082622554](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082622554) | 2026-12-21T20:31:30Z | 20 | success |
| [157082623439](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082623439) | 2026-12-21T20:49:29Z | 19 | success |
| [157164016690](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157164016690) | 2026-12-21T22:57:43Z | 20 | failure |
| [157208788010](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/157208788010) | 2026-12-22T00:11:56Z | 23 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156938236204](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938236204) | 2026-12-21T17:12:14Z | 17 | failure |
| [156938237288](https://github.com/ROCm/TheRock/actions/runs/50826274620/job/156938237288) | 2026-12-21T17:23:53Z | 17 | success |
| [156969394256](https://github.com/ROCm/TheRock/actions/runs/50840806074/job/156969394256) | 2026-12-21T17:58:16Z | 17 | failure |
| [156969396771](https://github.com/ROCm/TheRock/actions/runs/50840806074/job/156969396771) | 2026-12-21T18:32:09Z | 17 | failure |
| [157082623539](https://github.com/ROCm/TheRock/actions/runs/50876387991/job/157082623539) | 2026-12-21T21:00:32Z | 16 | success |

</details>

[Run 129](https://github.com/auppari81/slow-machine-detector/actions/runs/50935313183) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
