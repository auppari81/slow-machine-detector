# Slow test machine status

Generated 2026-12-16T21:42:14Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**1,120 distinct checks in 48 h.** Latest completion 2026-12-16T20:35:08Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 60 | 3 | 1 | 2026-12-16T19:08:26Z |
| wshctr-halobox-b13-01 | Flagged | open | 30 | 5 | 5 | 2026-12-16T18:32:50Z |
| wshctr-halobox-b48-05 | Flagged | open | 38 | 11 | 1 | 2026-12-16T17:20:37Z |
| wshsh11 | Flagged | open | 41 | 21 | 3 | 2026-12-16T20:24:47Z |
| wshsh14 | Flagged | open | 28 | 12 | 3 | 2026-12-16T18:48:38Z |
| wshsh15 | Flagged | open | 36 | 7 | 2 | 2026-12-16T19:43:55Z |
| wshsh16 | Flagged | open | 34 | 12 | 0 | 2026-12-16T20:18:49Z |
| wshsh2 | Flagged | open | 35 | 10 | 2 | 2026-12-16T20:19:48Z |
| wshsh3 | Flagged | open | 31 | 11 | 1 | 2026-12-16T18:49:01Z |
| wshsh4 | Flagged | open | 30 | 11 | 4 | 2026-12-16T19:01:53Z |
| wshsh5 | Flagged | open | 24 | 12 | 2 | 2026-12-16T18:48:40Z |
| wshsh6 | Flagged | open | 31 | 19 | 2 | 2026-12-16T19:00:07Z |
| wshsh8 | Flagged | open | 26 | 16 | 3 | 2026-12-16T20:35:08Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 88 | 0 | 0 | 2026-12-16T19:06:17Z |
| CS-ROC-DT043 | Clear | — | 86 | 1 | 0 | 2026-12-16T18:55:47Z |
| CS-RORDMZ-DT218 | Clear | — | 110 | 0 | 0 | 2026-12-16T19:05:54Z |
| CS-RORDMZ-DT238 | Clear | — | 90 | 0 | 0 | 2026-12-16T18:49:38Z |
| CS-RORDMZ-DT240 | Clear | — | 103 | 1 | 0 | 2026-12-16T19:06:20Z |
| CS-RORDMZ-DT242 | Clear | — | 104 | 1 | 0 | 2026-12-16T18:49:16Z |
| CS-RORDMZ-DT244 | Clear | — | 95 | 1 | 0 | 2026-12-16T18:49:33Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153545130358](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545130358) | 2026-12-16T17:08:21Z | 2 | failure |
| [153545131197](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131197) | 2026-12-16T17:31:12Z | 3 | success |
| [153675381084](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675381084) | 2026-12-16T18:26:31Z | 3 | success |
| [153675382970](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675382970) | 2026-12-16T18:36:35Z | 2 | success |
| [153675383529](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675383529) | 2026-12-16T19:08:26Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153675382539](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675382539) | 2026-12-16T18:23:07Z | 5 | failure |
| [153675382379](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675382379) | 2026-12-16T18:25:17Z | 5 | failure |
| [153675382810](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675382810) | 2026-12-16T18:27:55Z | 5 | failure |
| [153675383120](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675383120) | 2026-12-16T18:30:30Z | 6 | failure |
| [153675383034](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675383034) | 2026-12-16T18:32:50Z | 5 | failure |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153528948500](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528948500) | 2026-12-16T16:25:58Z | 11 | success |
| [153528950078](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528950078) | 2026-12-16T16:29:39Z | 11 | success |
| [153528950077](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528950077) | 2026-12-16T16:34:41Z | 10 | success |
| [153545130339](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545130339) | 2026-12-16T17:12:09Z | 11 | failure |
| [153545131729](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131729) | 2026-12-16T17:20:37Z | 10 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153248191213](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191213) | 2026-12-16T09:50:28Z | 21 | failure |
| [153286938458](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153286938458) | 2026-12-16T10:34:22Z | 21 | failure |
| [153671531051](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153671531051) | 2026-12-16T18:15:24Z | 21 | success |
| [153675382069](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675382069) | 2026-12-16T18:19:59Z | 21 | success |
| [153675382206](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675382206) | 2026-12-16T20:24:47Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153248191357](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191357) | 2026-12-16T08:03:44Z | 12 | success |
| [153248192135](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192135) | 2026-12-16T08:07:09Z | 12 | success |
| [153248192593](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192593) | 2026-12-16T09:10:28Z | 12 | failure |
| [153269896438](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896438) | 2026-12-16T11:13:43Z | 13 | failure |
| [153675381846](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675381846) | 2026-12-16T18:48:38Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153269896862](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896862) | 2026-12-16T09:27:42Z | 7 | success |
| [153286938226](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153286938226) | 2026-12-16T10:31:22Z | 7 | failure |
| [153393564039](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153393564039) | 2026-12-16T12:37:47Z | 7 | cancelled |
| [153545130359](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545130359) | 2026-12-16T17:16:31Z | 7 | failure |
| [153675383819](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675383819) | 2026-12-16T19:43:55Z | 11 | success |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153545131456](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131456) | 2026-12-16T17:07:50Z | 12 | success |
| [153545131091](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131091) | 2026-12-16T17:10:46Z | 12 | success |
| [153545131251](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131251) | 2026-12-16T17:40:36Z | 12 | success |
| [153675381719](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675381719) | 2026-12-16T18:45:27Z | 12 | success |
| [153675383963](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675383963) | 2026-12-16T20:18:49Z | 12 | success |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153528949252](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528949252) | 2026-12-16T16:32:29Z | 10 | success |
| [153528950179](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528950179) | 2026-12-16T17:05:31Z | 11 | failure |
| [153545131117](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131117) | 2026-12-16T17:41:44Z | 10 | failure |
| [153675381245](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675381245) | 2026-12-16T18:18:58Z | 11 | success |
| [153675382312](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675382312) | 2026-12-16T20:19:48Z | 10 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153248192722](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192722) | 2026-12-16T10:12:24Z | 11 | failure |
| [153345740516](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153345740516) | 2026-12-16T11:48:23Z | 11 | cancelled |
| [153528948947](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528948947) | 2026-12-16T16:18:47Z | 11 | success |
| [153528949556](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528949556) | 2026-12-16T17:45:32Z | 10 | success |
| [153675382377](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675382377) | 2026-12-16T18:49:01Z | 10 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153269896516](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896516) | 2026-12-16T10:05:45Z | 10 | failure |
| [153383328739](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153383328739) | 2026-12-16T12:05:45Z | 11 | failure |
| [153528948691](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528948691) | 2026-12-16T18:07:18Z | 11 | failure |
| [153675382055](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675382055) | 2026-12-16T18:48:20Z | 11 | failure |
| [153675385104](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675385104) | 2026-12-16T19:01:53Z | 11 | success |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153176831015](https://github.com/ROCm/TheRock/actions/runs/49658711850/job/153176831015) | 2026-12-16T05:33:15Z | 12 | success |
| [153176830521](https://github.com/ROCm/TheRock/actions/runs/49658711850/job/153176830521) | 2026-12-16T05:43:50Z | 12 | success |
| [153248191536](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191536) | 2026-12-16T09:20:19Z | 12 | success |
| [153286938791](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153286938791) | 2026-12-16T11:01:54Z | 12 | failure |
| [153675381751](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675381751) | 2026-12-16T18:48:40Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153248192992](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192992) | 2026-12-16T08:23:41Z | 18 | success |
| [153248193184](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248193184) | 2026-12-16T08:29:03Z | 19 | success |
| [153269895830](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269895830) | 2026-12-16T09:03:57Z | 22 | success |
| [153528948478](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528948478) | 2026-12-16T18:25:58Z | 18 | failure |
| [153675383095](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675383095) | 2026-12-16T19:00:07Z | 19 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153269896979](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896979) | 2026-12-16T09:48:37Z | 16 | success |
| [153286938481](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153286938481) | 2026-12-16T10:32:31Z | 17 | failure |
| [153528948647](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528948647) | 2026-12-16T16:27:36Z | 16 | success |
| [153528950698](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528950698) | 2026-12-16T18:31:19Z | 16 | failure |
| [153675383355](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675383355) | 2026-12-16T20:35:08Z | 16 | failure |

</details>

[Run 48](https://github.com/auppari81/slow-machine-detector/actions/runs/49911807785) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
