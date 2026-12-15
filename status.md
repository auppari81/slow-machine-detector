# Slow test machine status

Generated 2026-12-15T21:49:37Z

**12 flagged** · 7 clear · 7 stale · 0 with insufficient data

**1,024 distinct checks in 48 h.** Latest completion 2026-12-15T20:14:06Z. This poll removed 0 repeated job IDs and 107 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 49 | 2 | 0 | 2026-12-15T18:11:45Z |
| wshctr-halobox-b48-05 | Flagged | open | 30 | 11 | 4 | 2026-12-15T19:07:43Z |
| wshsh11 | Flagged | open | 38 | 21 | 4 | 2026-12-15T20:14:06Z |
| wshsh14 | Flagged | open | 26 | 12 | 4 | 2026-12-15T19:14:46Z |
| wshsh15 | Flagged | open | 32 | 7 | 3 | 2026-12-15T18:30:14Z |
| wshsh16 | Flagged | open | 32 | 12 | 2 | 2026-12-15T18:39:58Z |
| wshsh2 | Flagged | open | 30 | 10 | 3 | 2026-12-15T19:27:44Z |
| wshsh3 | Flagged | open | 27 | 11 | 3 | 2026-12-15T19:28:16Z |
| wshsh4 | Flagged | open | 27 | 10 | 3 | 2026-12-15T20:06:28Z |
| wshsh5 | Flagged | open | 22 | 12 | 3 | 2026-12-15T18:52:35Z |
| wshsh6 | Flagged | open | 19 | 19 | 5 | 2026-12-15T19:28:22Z |
| wshsh8 | Flagged | open | 16 | 16 | 1 | 2026-12-15T18:38:14Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 89 | 1 | 0 | 2026-12-15T18:14:53Z |
| CS-ROC-DT043 | Clear | — | 88 | 1 | 0 | 2026-12-15T18:15:36Z |
| CS-RORDMZ-DT218 | Clear | — | 106 | 1 | 1 | 2026-12-15T18:13:28Z |
| CS-RORDMZ-DT238 | Clear | — | 85 | 0 | 0 | 2026-12-15T18:15:17Z |
| CS-RORDMZ-DT240 | Clear | — | 107 | 0 | 0 | 2026-12-15T18:16:12Z |
| CS-RORDMZ-DT242 | Clear | — | 93 | 0 | 0 | 2026-12-15T18:15:14Z |
| CS-RORDMZ-DT244 | Clear | — | 108 | 1 | 0 | 2026-12-15T18:11:15Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152569021913](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569021913) | 2026-12-15T14:29:10Z | 3 | success |
| [152661109238](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152661109238) | 2026-12-15T15:44:48Z | 2 | success |
| [152740775057](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152740775057) | 2026-12-15T17:24:26Z | 2 | success |
| [152747230438](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230438) | 2026-12-15T17:35:33Z | 2 | success |
| [152747230653](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230653) | 2026-12-15T18:11:45Z | 2 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152524803463](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152524803463) | 2026-12-15T13:31:19Z | 11 | failure |
| [152569020340](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020340) | 2026-12-15T15:42:22Z | 11 | failure |
| [152747158243](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152747158243) | 2026-12-15T17:59:52Z | 12 | failure |
| [152747231896](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231896) | 2026-12-15T18:04:33Z | 12 | success |
| [152747231550](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231550) | 2026-12-15T19:07:43Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152569020351](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020351) | 2026-12-15T15:45:59Z | 21 | failure |
| [152684705568](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152684705568) | 2026-12-15T16:41:04Z | 21 | failure |
| [152747160379](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152747160379) | 2026-12-15T17:59:47Z | 21 | failure |
| [152747231450](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231450) | 2026-12-15T18:08:15Z | 21 | success |
| [152760301686](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152760301686) | 2026-12-15T20:14:06Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152524804208](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152524804208) | 2026-12-15T13:28:20Z | 12 | failure |
| [152718487919](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152718487919) | 2026-12-15T17:21:49Z | 12 | failure |
| [152747230407](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230407) | 2026-12-15T17:32:58Z | 12 | success |
| [152747230926](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230926) | 2026-12-15T18:10:22Z | 13 | failure |
| [152760301388](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152760301388) | 2026-12-15T19:14:46Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152486099914](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486099914) | 2026-12-15T13:38:15Z | 7 | failure |
| [152569020161](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020161) | 2026-12-15T14:07:06Z | 7 | success |
| [152569021115](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569021115) | 2026-12-15T15:09:56Z | 7 | failure |
| [152661110399](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152661110399) | 2026-12-15T16:09:38Z | 8 | failure |
| [152747230527](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230527) | 2026-12-15T18:30:14Z | 7 | success |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152661111157](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152661111157) | 2026-12-15T17:39:36Z | 11 | failure |
| [152747231479](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231479) | 2026-12-15T17:49:16Z | 12 | success |
| [152747232086](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747232086) | 2026-12-15T17:53:16Z | 12 | success |
| [152747231378](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231378) | 2026-12-15T18:05:54Z | 12 | success |
| [152747231247](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231247) | 2026-12-15T18:39:58Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152569020397](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020397) | 2026-12-15T13:42:08Z | 10 | success |
| [152569020268](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020268) | 2026-12-15T13:56:48Z | 10 | success |
| [152661109536](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152661109536) | 2026-12-15T16:39:40Z | 10 | failure |
| [152718487620](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152718487620) | 2026-12-15T17:21:38Z | 10 | failure |
| [152747230322](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230322) | 2026-12-15T19:27:44Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152486100390](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100390) | 2026-12-15T12:25:13Z | 10 | success |
| [152524803067](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152524803067) | 2026-12-15T12:41:34Z | 11 | success |
| [152524803767](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152524803767) | 2026-12-15T14:44:23Z | 11 | failure |
| [152684706086](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152684706086) | 2026-12-15T16:43:45Z | 15 | failure |
| [152747230229](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230229) | 2026-12-15T19:28:16Z | 14 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152569022619](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569022619) | 2026-12-15T14:33:48Z | 10 | success |
| [152661111077](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152661111077) | 2026-12-15T16:08:09Z | 10 | failure |
| [152747230014](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230014) | 2026-12-15T17:30:52Z | 12 | success |
| [152747230485](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230485) | 2026-12-15T18:03:31Z | 11 | failure |
| [152747231923](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231923) | 2026-12-15T20:06:28Z | 10 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152569020972](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020972) | 2026-12-15T14:49:47Z | 12 | failure |
| [152684705091](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152684705091) | 2026-12-15T16:39:35Z | 12 | failure |
| [152747229737](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747229737) | 2026-12-15T17:33:16Z | 11 | success |
| [152747231150](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231150) | 2026-12-15T17:49:22Z | 12 | success |
| [152747231677](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231677) | 2026-12-15T18:52:35Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152486099966](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486099966) | 2026-12-15T12:44:28Z | 20 | failure |
| [152524804404](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152524804404) | 2026-12-15T13:19:26Z | 20 | failure |
| [152524805035](https://github.com/ROCm/TheRock/actions/runs/49525973903/job/152524805035) | 2026-12-15T15:23:43Z | 19 | failure |
| [152684705276](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152684705276) | 2026-12-15T16:40:35Z | 19 | failure |
| [152747230194](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230194) | 2026-12-15T19:28:22Z | 19 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152569020253](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020253) | 2026-12-15T13:46:47Z | 17 | success |
| [152569020782](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020782) | 2026-12-15T14:25:19Z | 16 | success |
| [152747158126](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152747158126) | 2026-12-15T17:58:10Z | 16 | failure |
| [152747231928](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747231928) | 2026-12-15T18:02:49Z | 17 | success |
| [152747230974](https://github.com/ROCm/TheRock/actions/runs/49584016999/job/152747230974) | 2026-12-15T18:38:14Z | 16 | success |

</details>

[Run 34](https://github.com/auppari81/slow-machine-detector/actions/runs/49653999289) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
