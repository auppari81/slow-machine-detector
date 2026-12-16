# Slow test machine status

Generated 2026-12-16T14:34:11Z

**12 flagged** · 7 clear · 7 stale · 0 with insufficient data

**1,212 distinct checks in 48 h.** Latest completion 2026-12-16T13:00:58Z. This poll removed 41 repeated job IDs and 575 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 64 | 2 | 0 | 2026-12-16T13:00:58Z |
| wshctr-halobox-b48-05 | Flagged | open | 40 | 12 | 3 | 2026-12-16T12:50:45Z |
| wshsh11 | Flagged | open | 43 | 21 | 3 | 2026-12-16T10:34:22Z |
| wshsh14 | Flagged | open | 32 | 12 | 2 | 2026-12-16T11:13:43Z |
| wshsh15 | Flagged | open | 40 | 7 | 1 | 2026-12-16T12:37:47Z |
| wshsh16 | Flagged | open | 35 | 12 | 4 | 2026-12-16T12:06:10Z |
| wshsh2 | Flagged | open | 35 | 10 | 2 | 2026-12-16T08:37:52Z |
| wshsh3 | Flagged | open | 36 | 11 | 1 | 2026-12-16T11:48:23Z |
| wshsh4 | Flagged | open | 40 | 10 | 3 | 2026-12-16T12:05:45Z |
| wshsh5 | Flagged | open | 25 | 12 | 2 | 2026-12-16T11:01:54Z |
| wshsh6 | Flagged | open | 33 | 19 | 0 | 2026-12-16T09:03:57Z |
| wshsh8 | Flagged | open | 24 | 17 | 2 | 2026-12-16T10:32:31Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 99 | 0 | 0 | 2026-12-16T12:51:46Z |
| CS-ROC-DT043 | Clear | — | 98 | 1 | 0 | 2026-12-16T11:37:35Z |
| CS-RORDMZ-DT218 | Clear | — | 120 | 0 | 0 | 2026-12-16T10:48:00Z |
| CS-RORDMZ-DT238 | Clear | — | 99 | 0 | 0 | 2026-12-16T10:42:34Z |
| CS-RORDMZ-DT240 | Clear | — | 120 | 0 | 0 | 2026-12-16T10:09:59Z |
| CS-RORDMZ-DT242 | Clear | — | 112 | 1 | 0 | 2026-12-16T12:13:29Z |
| CS-RORDMZ-DT244 | Clear | — | 117 | 1 | 0 | 2026-12-16T10:38:01Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153269896905](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896905) | 2026-12-16T10:01:27Z | 3 | success |
| [153345739632](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153345739632) | 2026-12-16T10:47:50Z | 2 | success |
| [153383329570](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153383329570) | 2026-12-16T12:14:39Z | 3 | success |
| [153410509859](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153410509859) | 2026-12-16T12:27:44Z | 2 | success |
| [153432349467](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153432349467) | 2026-12-16T13:00:58Z | 2 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153248191320](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191320) | 2026-12-16T08:03:15Z | 12 | success |
| [153248192422](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192422) | 2026-12-16T08:35:00Z | 12 | success |
| [153286938899](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153286938899) | 2026-12-16T10:32:17Z | 12 | failure |
| [153345737857](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153345737857) | 2026-12-16T11:35:49Z | 11 | failure |
| [153410509434](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153410509434) | 2026-12-16T12:50:45Z | 11 | failure |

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
| [153269896175](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896175) | 2026-12-16T08:49:37Z | 11 | success |
| [153269896418](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896418) | 2026-12-16T09:19:56Z | 7 | success |
| [153269896862](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896862) | 2026-12-16T09:27:42Z | 7 | success |
| [153286938226](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153286938226) | 2026-12-16T10:31:22Z | 7 | failure |
| [153393564039](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153393564039) | 2026-12-16T12:37:47Z | 7 | cancelled |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153155056275](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153155056275) | 2026-12-16T05:33:16Z | 12 | failure |
| [153248191286](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191286) | 2026-12-16T08:02:41Z | 12 | success |
| [153248192287](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192287) | 2026-12-16T09:05:49Z | 12 | failure |
| [153269896569](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896569) | 2026-12-16T11:09:08Z | 12 | failure |
| [153383328225](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153383328225) | 2026-12-16T12:06:10Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153155056500](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153155056500) | 2026-12-16T05:21:14Z | 10 | success |
| [153176830753](https://github.com/ROCm/TheRock/actions/runs/49658711850/job/153176830753) | 2026-12-16T05:25:28Z | 11 | success |
| [153193635160](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153193635160) | 2026-12-16T07:56:30Z | 11 | failure |
| [153248191573](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191573) | 2026-12-16T08:04:41Z | 10 | success |
| [153248192501](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192501) | 2026-12-16T08:37:52Z | 10 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153248191011](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191011) | 2026-12-16T07:49:07Z | 15 | success |
| [153248191651](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191651) | 2026-12-16T08:00:57Z | 10 | success |
| [153248191804](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191804) | 2026-12-16T08:09:44Z | 11 | success |
| [153248192722](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192722) | 2026-12-16T10:12:24Z | 11 | failure |
| [153345740516](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153345740516) | 2026-12-16T11:48:23Z | 11 | cancelled |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153248191807](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191807) | 2026-12-16T08:26:41Z | 10 | success |
| [153269895527](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269895527) | 2026-12-16T08:29:48Z | 11 | success |
| [153269895859](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269895859) | 2026-12-16T09:03:01Z | 10 | failure |
| [153269896516](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896516) | 2026-12-16T10:05:45Z | 10 | failure |
| [153383328739](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153383328739) | 2026-12-16T12:05:45Z | 11 | failure |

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
| [153248191417](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191417) | 2026-12-16T08:08:48Z | 21 | success |
| [153248192691](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192691) | 2026-12-16T08:18:22Z | 19 | success |
| [153248192992](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248192992) | 2026-12-16T08:23:41Z | 18 | success |
| [153248193184](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248193184) | 2026-12-16T08:29:03Z | 19 | success |
| [153269895830](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269895830) | 2026-12-16T09:03:57Z | 22 | success |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153248191095](https://github.com/ROCm/TheRock/actions/runs/49733513369/job/153248191095) | 2026-12-16T08:20:07Z | 19 | failure |
| [153269896206](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896206) | 2026-12-16T08:55:01Z | 20 | success |
| [153269896153](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896153) | 2026-12-16T09:31:19Z | 16 | success |
| [153269896979](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896979) | 2026-12-16T09:48:37Z | 16 | success |
| [153286938481](https://github.com/ROCm/TheRock/actions/runs/49701410898/job/153286938481) | 2026-12-16T10:32:31Z | 17 | failure |

</details>

[Run 43](https://github.com/auppari81/slow-machine-detector/actions/runs/49810240344) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
