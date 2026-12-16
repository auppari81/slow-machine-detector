# Slow test machine status

Generated 2026-12-16T08:03:46Z

**12 flagged** · 7 clear · 7 stale · 0 with insufficient data

**1,072 distinct checks in 48 h.** Latest completion 2026-12-16T05:41:54Z. This poll removed 60 repeated job IDs and 287 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 52 | 2 | 0 | 2026-12-16T02:35:15Z |
| wshctr-halobox-b48-05 | Flagged | open | 29 | 12 | 3 | 2026-12-16T04:30:28Z |
| wshsh11 | Flagged | open | 40 | 21 | 3 | 2026-12-16T05:13:50Z |
| wshsh14 | Flagged | open | 29 | 12 | 3 | 2026-12-16T03:27:33Z |
| wshsh15 | Flagged | open | 33 | 7 | 4 | 2026-12-16T01:04:33Z |
| wshsh16 | Flagged | open | 32 | 12 | 2 | 2026-12-15T21:55:43Z |
| wshsh2 | Flagged | open | 31 | 10 | 5 | 2026-12-16T02:26:11Z |
| wshsh3 | Flagged | open | 30 | 11 | 2 | 2026-12-16T00:38:59Z |
| wshsh4 | Flagged | open | 28 | 11 | 3 | 2026-12-16T00:34:24Z |
| wshsh5 | Flagged | open | 21 | 12 | 2 | 2026-12-16T00:55:40Z |
| wshsh6 | Flagged | open | 23 | 18 | 3 | 2026-12-16T00:35:18Z |
| wshsh8 | Flagged | open | 17 | 16 | 1 | 2026-12-15T21:19:34Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 91 | 1 | 0 | 2026-12-16T00:34:54Z |
| CS-ROC-DT043 | Clear | — | 91 | 1 | 0 | 2026-12-16T00:46:25Z |
| CS-RORDMZ-DT218 | Clear | — | 112 | 0 | 0 | 2026-12-16T00:27:22Z |
| CS-RORDMZ-DT238 | Clear | — | 91 | 1 | 0 | 2026-12-16T05:41:54Z |
| CS-RORDMZ-DT240 | Clear | — | 112 | 1 | 0 | 2026-12-16T02:52:51Z |
| CS-RORDMZ-DT242 | Clear | — | 97 | 1 | 0 | 2026-12-15T21:13:28Z |
| CS-RORDMZ-DT244 | Clear | — | 113 | 0 | 0 | 2026-12-16T00:35:57Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152887689299](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689299) | 2026-12-15T20:59:39Z | 3 | success |
| [152887689221](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689221) | 2026-12-15T21:02:46Z | 2 | success |
| [152887689235](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689235) | 2026-12-15T21:36:48Z | 2 | success |
| [153023576382](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/153023576382) | 2026-12-16T00:24:01Z | 2 | success |
| [153100211494](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/153100211494) | 2026-12-16T02:35:15Z | 6 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152747231896](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231896) | 2026-12-15T18:04:33Z | 12 | success |
| [152747231550](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231550) | 2026-12-15T19:07:43Z | 11 | failure |
| [152999266724](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152999266724) | 2026-12-15T23:56:10Z | 12 | failure |
| [153023576297](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/153023576297) | 2026-12-16T00:27:36Z | 12 | success |
| [153100212061](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/153100212061) | 2026-12-16T04:30:28Z | 12 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152760301686](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152760301686) | 2026-12-15T20:14:06Z | 21 | failure |
| [152887688970](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887688970) | 2026-12-15T21:08:29Z | 21 | success |
| [152887689513](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689513) | 2026-12-15T21:58:08Z | 21 | failure |
| [153023577764](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/153023577764) | 2026-12-16T00:35:29Z | 21 | failure |
| [153158055485](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/153158055485) | 2026-12-16T05:13:50Z | 20 | cancelled |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152887688458](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887688458) | 2026-12-15T20:43:51Z | 13 | success |
| [152887688339](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887688339) | 2026-12-15T21:17:17Z | 12 | failure |
| [152887689486](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689486) | 2026-12-15T22:05:09Z | 16 | failure |
| [153035761643](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/153035761643) | 2026-12-16T00:59:09Z | 12 | failure |
| [153125449914](https://github.com/ROCm/TheRock/actions/runs/49705778093/job/153125449914) | 2026-12-16T03:27:33Z | 12 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152569021115](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569021115) | 2026-12-15T15:09:56Z | 7 | failure |
| [152661110399](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152661110399) | 2026-12-15T16:09:38Z | 8 | failure |
| [152747230527](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230527) | 2026-12-15T18:30:14Z | 7 | success |
| [152887688817](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887688817) | 2026-12-15T21:54:48Z | 7 | failure |
| [153023577702](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/153023577702) | 2026-12-16T01:04:33Z | 7 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152747231479](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231479) | 2026-12-15T17:49:16Z | 12 | success |
| [152747232086](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747232086) | 2026-12-15T17:53:16Z | 12 | success |
| [152747231378](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231378) | 2026-12-15T18:05:54Z | 12 | success |
| [152747231247](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231247) | 2026-12-15T18:39:58Z | 12 | failure |
| [152887688860](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887688860) | 2026-12-15T21:55:43Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152747230322](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230322) | 2026-12-15T19:27:44Z | 11 | failure |
| [152887688434](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887688434) | 2026-12-15T21:12:47Z | 10 | failure |
| [152887689484](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689484) | 2026-12-15T22:15:57Z | 10 | failure |
| [152958769980](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152958769980) | 2026-12-15T23:20:04Z | 10 | failure |
| [153035761795](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/153035761795) | 2026-12-16T02:26:11Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152887688411](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887688411) | 2026-12-15T21:07:01Z | 11 | failure |
| [152887689251](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689251) | 2026-12-15T21:15:26Z | 11 | success |
| [152887689625](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689625) | 2026-12-15T21:19:08Z | 10 | success |
| [152887689413](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689413) | 2026-12-15T21:25:20Z | 10 | success |
| [153023577661](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/153023577661) | 2026-12-16T00:38:59Z | 11 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152747230014](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230014) | 2026-12-15T17:30:52Z | 12 | success |
| [152747230485](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230485) | 2026-12-15T18:03:31Z | 11 | failure |
| [152747231923](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231923) | 2026-12-15T20:06:28Z | 10 | failure |
| [152887689383](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689383) | 2026-12-15T21:40:52Z | 11 | success |
| [153023577280](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/153023577280) | 2026-12-16T00:34:24Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152684705091](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152684705091) | 2026-12-15T16:39:35Z | 12 | failure |
| [152747229737](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747229737) | 2026-12-15T17:33:16Z | 11 | success |
| [152747231150](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231150) | 2026-12-15T17:49:22Z | 12 | success |
| [152747231677](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231677) | 2026-12-15T18:52:35Z | 12 | failure |
| [153035760927](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/153035760927) | 2026-12-16T00:55:40Z | 12 | success |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152887688483](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887688483) | 2026-12-15T20:38:02Z | 18 | success |
| [152887688792](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887688792) | 2026-12-15T21:12:19Z | 18 | failure |
| [152887689209](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689209) | 2026-12-15T21:39:43Z | 19 | success |
| [152958244854](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152958244854) | 2026-12-15T23:12:47Z | 18 | failure |
| [153023577371](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/153023577371) | 2026-12-16T00:35:18Z | 18 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152569020782](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020782) | 2026-12-15T14:25:19Z | 16 | success |
| [152747158126](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152747158126) | 2026-12-15T17:58:10Z | 16 | failure |
| [152747231928](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231928) | 2026-12-15T18:02:49Z | 17 | success |
| [152747230974](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230974) | 2026-12-15T18:38:14Z | 16 | success |
| [152887689496](https://github.com/ROCm/TheRock/actions/runs/49623138256/job/152887689496) | 2026-12-15T21:19:34Z | 16 | success |

</details>

[Run 40](https://github.com/auppari81/slow-machine-detector/actions/runs/49745854020) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
