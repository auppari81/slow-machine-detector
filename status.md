# Slow test machine status

Generated 2026-12-16T11:54:45Z

**12 flagged** · 7 clear · 7 stale · 0 with insufficient data

**1,129 distinct checks in 48 h.** Latest completion 2026-12-16T11:13:43Z. This poll removed 40 repeated job IDs and 91 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 57 | 3 | 0 | 2026-12-16T10:01:27Z |
| wshctr-halobox-b48-05 | Flagged | open | 32 | 12 | 1 | 2026-12-16T05:51:55Z |
| wshsh11 | Flagged | open | 43 | 21 | 3 | 2026-12-16T05:51:28Z |
| wshsh14 | Flagged | open | 31 | 12 | 4 | 2026-12-16T11:13:43Z |
| wshsh15 | Flagged | open | 38 | 7 | 0 | 2026-12-16T09:27:42Z |
| wshsh16 | Flagged | open | 32 | 12 | 4 | 2026-12-16T11:09:08Z |
| wshsh2 | Flagged | open | 33 | 11 | 4 | 2026-12-16T07:56:30Z |
| wshsh3 | Flagged | open | 29 | 11 | 2 | 2026-12-16T01:50:22Z |
| wshsh4 | Flagged | open | 34 | 10 | 4 | 2026-12-16T10:05:45Z |
| wshsh5 | Flagged | open | 22 | 12 | 1 | 2026-12-16T05:43:50Z |
| wshsh6 | Flagged | open | 28 | 19 | 0 | 2026-12-16T09:03:57Z |
| wshsh8 | Flagged | open | 22 | 17 | 1 | 2026-12-16T09:48:37Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 91 | 1 | 0 | 2026-12-16T08:53:03Z |
| CS-ROC-DT043 | Clear | — | 93 | 1 | 0 | 2026-12-16T10:07:52Z |
| CS-RORDMZ-DT218 | Clear | — | 120 | 0 | 0 | 2026-12-16T10:01:32Z |
| CS-RORDMZ-DT238 | Clear | — | 94 | 0 | 0 | 2026-12-16T10:42:34Z |
| CS-RORDMZ-DT240 | Clear | — | 115 | 0 | 0 | 2026-12-16T09:41:48Z |
| CS-RORDMZ-DT242 | Clear | — | 102 | 0 | 0 | 2026-12-16T10:10:29Z |
| CS-RORDMZ-DT244 | Clear | — | 113 | 0 | 0 | 2026-12-16T09:22:55Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153100211494](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/153100211494) | 2026-12-16T02:35:15Z | 6 | success |
| [153176830683](https://github.com/ROCm/TheRock/actions/runs/49658711850/job/153176830683) | 2026-12-16T05:31:17Z | 3 | success |
| [153176830621](https://github.com/ROCm/TheRock/actions/runs/49658711850/job/153176830621) | 2026-12-16T05:41:56Z | 3 | success |
| [153269895967](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269895967) | 2026-12-16T08:51:40Z | 3 | success |
| [153269896905](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896905) | 2026-12-16T10:01:27Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153023576297](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/153023576297) | 2026-12-16T00:27:36Z | 12 | success |
| [153065497186](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153065497186) | 2026-12-16T01:21:33Z | 12 | success |
| [153065497364](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153065497364) | 2026-12-16T01:24:40Z | 11 | success |
| [153100212061](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/153100212061) | 2026-12-16T04:30:28Z | 12 | failure |
| [153158359966](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153158359966) | 2026-12-16T05:51:55Z | 12 | cancelled |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153023577764](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/153023577764) | 2026-12-16T00:35:29Z | 21 | failure |
| [153065496599](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153065496599) | 2026-12-16T01:21:58Z | 21 | success |
| [153065497330](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153065497330) | 2026-12-16T01:56:47Z | 21 | failure |
| [153158055485](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/153158055485) | 2026-12-16T05:13:50Z | 20 | cancelled |
| [153176830314](https://github.com/ROCm/TheRock/actions/runs/49658711850/job/153176830314) | 2026-12-16T05:51:28Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152887689486](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689486) | 2026-12-15T22:05:09Z | 16 | failure |
| [153035761643](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/153035761643) | 2026-12-16T00:59:09Z | 12 | failure |
| [153065496696](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153065496696) | 2026-12-16T01:51:19Z | 12 | failure |
| [153125449914](https://github.com/ROCm/TheRock/actions/runs/49705778093/job/153125449914) | 2026-12-16T03:27:33Z | 12 | success |
| [153269896438](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896438) | 2026-12-16T11:13:43Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153065496438](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153065496438) | 2026-12-16T01:23:38Z | 8 | success |
| [153065496798](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153065496798) | 2026-12-16T01:27:01Z | 7 | success |
| [153269896175](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896175) | 2026-12-16T08:49:37Z | 11 | success |
| [153269896418](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896418) | 2026-12-16T09:19:56Z | 7 | success |
| [153269896862](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896862) | 2026-12-16T09:27:42Z | 7 | success |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152747231247](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231247) | 2026-12-15T18:39:58Z | 12 | failure |
| [152887688860](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887688860) | 2026-12-15T21:55:43Z | 12 | failure |
| [153065496302](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153065496302) | 2026-12-16T01:20:27Z | 13 | success |
| [153065496988](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153065496988) | 2026-12-16T01:43:48Z | 13 | failure |
| [153269896569](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896569) | 2026-12-16T11:09:08Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152887689484](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689484) | 2026-12-15T22:15:57Z | 10 | failure |
| [152958769980](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152958769980) | 2026-12-15T23:20:04Z | 10 | failure |
| [153035761795](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/153035761795) | 2026-12-16T02:26:11Z | 11 | failure |
| [153176830753](https://github.com/ROCm/TheRock/actions/runs/49658711850/job/153176830753) | 2026-12-16T05:25:28Z | 11 | success |
| [153193635160](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153193635160) | 2026-12-16T07:56:30Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152887689251](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689251) | 2026-12-15T21:15:26Z | 11 | success |
| [152887689625](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689625) | 2026-12-15T21:19:08Z | 10 | success |
| [152887689413](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689413) | 2026-12-15T21:25:20Z | 10 | success |
| [153023577661](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/153023577661) | 2026-12-16T00:38:59Z | 11 | failure |
| [153065496585](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153065496585) | 2026-12-16T01:50:22Z | 11 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153065497157](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153065497157) | 2026-12-16T01:24:12Z | 10 | failure |
| [153065497475](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153065497475) | 2026-12-16T03:26:56Z | 11 | failure |
| [153269895527](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269895527) | 2026-12-16T08:29:48Z | 11 | success |
| [153269895859](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269895859) | 2026-12-16T09:03:01Z | 10 | failure |
| [153269896516](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896516) | 2026-12-16T10:05:45Z | 10 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152747231677](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231677) | 2026-12-15T18:52:35Z | 12 | failure |
| [153035760927](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/153035760927) | 2026-12-16T00:55:40Z | 12 | success |
| [153065496311](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153065496311) | 2026-12-16T01:26:38Z | 13 | success |
| [153176831015](https://github.com/ROCm/TheRock/actions/runs/49658711850/job/153176831015) | 2026-12-16T05:33:15Z | 12 | success |
| [153176830521](https://github.com/ROCm/TheRock/actions/runs/49658711850/job/153176830521) | 2026-12-16T05:43:50Z | 12 | success |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153063159646](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153063159646) | 2026-12-16T01:17:04Z | 20 | success |
| [153065496835](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153065496835) | 2026-12-16T01:29:38Z | 19 | success |
| [153176830851](https://github.com/ROCm/TheRock/actions/runs/49658711850/job/153176830851) | 2026-12-16T05:28:07Z | 19 | success |
| [153176831124](https://github.com/ROCm/TheRock/actions/runs/49658711850/job/153176831124) | 2026-12-16T06:02:37Z | 19 | success |
| [153269895830](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269895830) | 2026-12-16T09:03:57Z | 22 | success |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153065496688](https://github.com/ROCm/TheRock/actions/runs/49668155510/job/153065496688) | 2026-12-16T01:24:17Z | 17 | success |
| [153176830338](https://github.com/ROCm/TheRock/actions/runs/49658711850/job/153176830338) | 2026-12-16T05:50:17Z | 17 | failure |
| [153269896206](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896206) | 2026-12-16T08:55:01Z | 20 | success |
| [153269896153](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896153) | 2026-12-16T09:31:19Z | 16 | success |
| [153269896979](https://github.com/ROCm/TheRock/actions/runs/49740744731/job/153269896979) | 2026-12-16T09:48:37Z | 16 | success |

</details>

[Run 42](https://github.com/auppari81/slow-machine-detector/actions/runs/49788118768) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
