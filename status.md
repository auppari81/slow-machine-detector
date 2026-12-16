# Slow test machine status

Generated 2026-12-16T19:44:03Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**1,181 distinct checks in 48 h.** Latest completion 2026-12-16T18:31:19Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 63 | 3 | 1 | 2026-12-16T17:31:12Z |
| wshctr-halobox-b13-01 | Flagged | open | 23 | 5 | 5 | 2026-12-16T17:17:15Z |
| wshctr-halobox-b48-05 | Flagged | open | 41 | 11 | 1 | 2026-12-16T17:20:37Z |
| wshsh11 | Flagged | open | 38 | 21 | 3 | 2026-12-16T10:34:22Z |
| wshsh14 | Flagged | open | 29 | 12 | 2 | 2026-12-16T11:13:43Z |
| wshsh15 | Flagged | open | 38 | 7 | 2 | 2026-12-16T17:16:31Z |
| wshsh16 | Flagged | open | 35 | 12 | 1 | 2026-12-16T17:40:36Z |
| wshsh2 | Flagged | open | 34 | 10 | 3 | 2026-12-16T17:41:44Z |
| wshsh3 | Flagged | open | 32 | 11 | 1 | 2026-12-16T17:45:32Z |
| wshsh4 | Flagged | open | 37 | 11 | 4 | 2026-12-16T18:07:18Z |
| wshsh5 | Flagged | open | 24 | 12 | 2 | 2026-12-16T11:01:54Z |
| wshsh6 | Flagged | open | 33 | 19 | 1 | 2026-12-16T18:25:58Z |
| wshsh8 | Flagged | open | 26 | 16 | 2 | 2026-12-16T18:31:19Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 95 | 0 | 0 | 2026-12-16T17:19:39Z |
| CS-ROC-DT043 | Clear | — | 93 | 1 | 0 | 2026-12-16T17:21:07Z |
| CS-RORDMZ-DT218 | Clear | — | 116 | 0 | 0 | 2026-12-16T17:17:20Z |
| CS-RORDMZ-DT238 | Clear | — | 95 | 1 | 0 | 2026-12-16T17:19:28Z |
| CS-RORDMZ-DT240 | Clear | — | 110 | 0 | 0 | 2026-12-16T17:29:29Z |
| CS-RORDMZ-DT242 | Clear | — | 111 | 1 | 0 | 2026-12-16T17:20:18Z |
| CS-RORDMZ-DT244 | Clear | — | 108 | 0 | 0 | 2026-12-16T17:17:20Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153528947885](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528947885) | 2026-12-16T16:30:04Z | 3 | success |
| [153528950107](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528950107) | 2026-12-16T16:41:48Z | 2 | success |
| [153545130394](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545130394) | 2026-12-16T16:45:46Z | 3 | success |
| [153545130358](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545130358) | 2026-12-16T17:08:21Z | 2 | failure |
| [153545131197](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131197) | 2026-12-16T17:31:12Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153545131287](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131287) | 2026-12-16T17:05:10Z | 5 | failure |
| [153545131193](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131193) | 2026-12-16T17:08:31Z | 5 | failure |
| [153545131670](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131670) | 2026-12-16T17:11:04Z | 5 | failure |
| [153545131201](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131201) | 2026-12-16T17:14:16Z | 5 | failure |
| [153545131806](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131806) | 2026-12-16T17:17:15Z | 5 | failure |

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
| [153155056271](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153155056271) | 2026-12-16T04:41:27Z | 21 | success |
| [153158055485](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/153158055485) | 2026-12-16T05:13:50Z | 20 | cancelled |
| [153176830314](https://github.com/ROCm/TheRock/actions/runs/49658711850/job/153176830314) | 2026-12-16T05:51:28Z | 21 | failure |
| [153248191213](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191213) | 2026-12-16T09:50:28Z | 21 | failure |
| [153286938458](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153286938458) | 2026-12-16T10:34:22Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153125449914](https://github.com/ROCm/TheRock/actions/runs/49705778093/job/153125449914) | 2026-12-16T03:27:33Z | 12 | success |
| [153248191357](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191357) | 2026-12-16T08:03:44Z | 12 | success |
| [153248192135](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192135) | 2026-12-16T08:07:09Z | 12 | success |
| [153248192593](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192593) | 2026-12-16T09:10:28Z | 12 | failure |
| [153269896438](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896438) | 2026-12-16T11:13:43Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153269896418](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896418) | 2026-12-16T09:19:56Z | 7 | success |
| [153269896862](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896862) | 2026-12-16T09:27:42Z | 7 | success |
| [153286938226](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153286938226) | 2026-12-16T10:31:22Z | 7 | failure |
| [153393564039](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153393564039) | 2026-12-16T12:37:47Z | 7 | cancelled |
| [153545130359](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545130359) | 2026-12-16T17:16:31Z | 7 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153528947891](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528947891) | 2026-12-16T16:51:09Z | 12 | failure |
| [153545130981](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545130981) | 2026-12-16T17:04:11Z | 12 | success |
| [153545131456](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131456) | 2026-12-16T17:07:50Z | 12 | success |
| [153545131091](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131091) | 2026-12-16T17:10:46Z | 12 | success |
| [153545131251](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131251) | 2026-12-16T17:40:36Z | 12 | success |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153248191573](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191573) | 2026-12-16T08:04:41Z | 10 | success |
| [153248192501](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192501) | 2026-12-16T08:37:52Z | 10 | failure |
| [153528949252](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528949252) | 2026-12-16T16:32:29Z | 10 | success |
| [153528950179](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528950179) | 2026-12-16T17:05:31Z | 11 | failure |
| [153545131117](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131117) | 2026-12-16T17:41:44Z | 10 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153248191804](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191804) | 2026-12-16T08:09:44Z | 11 | success |
| [153248192722](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192722) | 2026-12-16T10:12:24Z | 11 | failure |
| [153345740516](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153345740516) | 2026-12-16T11:48:23Z | 11 | cancelled |
| [153528948947](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528948947) | 2026-12-16T16:18:47Z | 11 | success |
| [153528949556](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528949556) | 2026-12-16T17:45:32Z | 10 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153269895527](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269895527) | 2026-12-16T08:29:48Z | 11 | success |
| [153269895859](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269895859) | 2026-12-16T09:03:01Z | 10 | failure |
| [153269896516](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896516) | 2026-12-16T10:05:45Z | 10 | failure |
| [153383328739](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153383328739) | 2026-12-16T12:05:45Z | 11 | failure |
| [153528948691](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528948691) | 2026-12-16T18:07:18Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153155056365](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153155056365) | 2026-12-16T05:28:40Z | 12 | failure |
| [153176831015](https://github.com/ROCm/TheRock/actions/runs/49658711850/job/153176831015) | 2026-12-16T05:33:15Z | 12 | success |
| [153176830521](https://github.com/ROCm/TheRock/actions/runs/49658711850/job/153176830521) | 2026-12-16T05:43:50Z | 12 | success |
| [153248191536](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191536) | 2026-12-16T09:20:19Z | 12 | success |
| [153286938791](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153286938791) | 2026-12-16T11:01:54Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153248192691](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192691) | 2026-12-16T08:18:22Z | 19 | success |
| [153248192992](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192992) | 2026-12-16T08:23:41Z | 18 | success |
| [153248193184](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248193184) | 2026-12-16T08:29:03Z | 19 | success |
| [153269895830](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269895830) | 2026-12-16T09:03:57Z | 22 | success |
| [153528948478](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528948478) | 2026-12-16T18:25:58Z | 18 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153269896153](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896153) | 2026-12-16T09:31:19Z | 16 | success |
| [153269896979](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896979) | 2026-12-16T09:48:37Z | 16 | success |
| [153286938481](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153286938481) | 2026-12-16T10:32:31Z | 17 | failure |
| [153528948647](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528948647) | 2026-12-16T16:27:36Z | 16 | success |
| [153528950698](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528950698) | 2026-12-16T18:31:19Z | 16 | failure |

</details>

[Run 47](https://github.com/auppari81/slow-machine-detector/actions/runs/49887401074) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
