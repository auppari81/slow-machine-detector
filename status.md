# Slow test machine status

Generated 2026-12-29T02:47:42Z

**13 flagged** · 7 clear · 8 stale · 0 with insufficient data

**286 distinct checks in 48 h.** Latest completion 2026-12-28T21:34:52Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 10 | 4 | 0 | 2026-12-28T21:02:23Z |
| wshctr-halobox-b48-05 | Flagged | open | 6 | 11 | 3 | 2026-12-28T20:48:31Z |
| wshsh1 | Flagged | open | 23 | 6 | 0 | 2026-12-28T20:51:43Z |
| wshsh11 | Flagged | open | 7 | 22 | 2 | 2026-12-28T21:01:23Z |
| wshsh14 | Flagged | open | 10 | 13 | 3 | 2026-12-28T21:19:56Z |
| wshsh15 | Flagged | open | 7 | 8 | 1 | 2026-12-28T20:49:43Z |
| wshsh16 | Flagged | open | 11 | 13 | 3 | 2026-12-28T21:34:52Z |
| wshsh2 | Flagged | open | 6 | 11 | 4 | 2026-12-28T20:49:47Z |
| wshsh3 | Flagged | open | 11 | 3 | 1 | 2026-12-28T20:42:20Z |
| wshsh4 | Flagged | open | 10 | 11 | 3 | 2026-12-28T20:49:42Z |
| wshsh5 | Flagged | open | 13 | 13 | 0 | 2026-12-28T20:53:20Z |
| wshsh6 | Flagged | open | 9 | 20 | 2 | 2026-12-28T20:50:35Z |
| wshsh8 | Flagged | open | 9 | 18 | 2 | 2026-12-28T20:50:18Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshctr-halobox-b13-01 | Stale | open | 0 | 5 | 1 | 2026-12-26T10:47:09Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 20 | 1 | 0 | 2026-12-28T20:51:04Z |
| CS-ROC-DT043 | Clear | — | 23 | 0 | 0 | 2026-12-28T20:47:36Z |
| CS-RORDMZ-DT218 | Clear | — | 27 | 1 | 0 | 2026-12-28T20:43:40Z |
| CS-RORDMZ-DT238 | Clear | — | 22 | 0 | 0 | 2026-12-28T20:43:50Z |
| CS-RORDMZ-DT240 | Clear | — | 19 | 1 | 0 | 2026-12-28T20:51:42Z |
| CS-RORDMZ-DT242 | Clear | — | 24 | 1 | 0 | 2026-12-28T20:44:04Z |
| CS-RORDMZ-DT244 | Clear | — | 19 | 1 | 0 | 2026-12-28T20:52:19Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161907897300](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907897300) | 2026-12-28T18:11:27Z | 5 | success |
| [162007877799](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877799) | 2026-12-28T20:20:21Z | 4 | success |
| [162007877898](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877898) | 2026-12-28T20:27:28Z | 5 | success |
| [162007878429](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007878429) | 2026-12-28T20:38:53Z | 4 | success |
| [162007879398](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007879398) | 2026-12-28T21:02:23Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161558101135](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161558101135) | 2026-12-28T07:33:35Z | 11 | failure |
| [161593306956](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593306956) | 2026-12-28T10:53:31Z | 11 | cancelled |
| [161906475347](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161906475347) | 2026-12-28T17:29:56Z | 11 | success |
| [161907896847](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896847) | 2026-12-28T18:02:40Z | 11 | failure |
| [162007877257](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877257) | 2026-12-28T20:48:31Z | 12 | failure |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162007877041](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877041) | 2026-12-28T20:23:30Z | 6 | success |
| [162007878114](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007878114) | 2026-12-28T20:27:25Z | 6 | success |
| [162007878213](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007878213) | 2026-12-28T20:32:24Z | 6 | success |
| [162007879073](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007879073) | 2026-12-28T20:39:33Z | 6 | success |
| [162007879306](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007879306) | 2026-12-28T20:51:43Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161713340522](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161713340522) | 2026-12-28T12:37:18Z | 21 | failure |
| [161907896709](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896709) | 2026-12-28T19:34:11Z | 22 | failure |
| [162007877458](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877458) | 2026-12-28T20:28:49Z | 22 | success |
| [162007878445](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007878445) | 2026-12-28T20:39:48Z | 22 | success |
| [162007879450](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007879450) | 2026-12-28T21:01:23Z | 24 | success |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161524716292](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161524716292) | 2026-12-28T06:14:14Z | 13 | failure |
| [161907896600](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896600) | 2026-12-28T17:33:10Z | 12 | success |
| [161907897342](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907897342) | 2026-12-28T18:06:42Z | 13 | failure |
| [162005967231](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162005967231) | 2026-12-28T20:16:24Z | 13 | success |
| [162007877576](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877576) | 2026-12-28T21:19:56Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161593307229](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593307229) | 2026-12-28T10:53:44Z | 8 | cancelled |
| [161678122591](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161678122591) | 2026-12-28T11:25:22Z | 8 | success |
| [161907896590](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896590) | 2026-12-28T17:43:43Z | 8 | success |
| [161907897698](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907897698) | 2026-12-28T18:52:03Z | 8 | success |
| [162007877673](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877673) | 2026-12-28T20:49:43Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161678123423](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161678123423) | 2026-12-28T11:59:08Z | 13 | failure |
| [161907896510](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896510) | 2026-12-28T17:42:53Z | 12 | success |
| [161907897826](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907897826) | 2026-12-28T18:39:37Z | 13 | failure |
| [162007877196](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877196) | 2026-12-28T20:31:46Z | 13 | success |
| [162007879048](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007879048) | 2026-12-28T21:34:52Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161099077456](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077456) | 2026-12-27T12:08:03Z | 11 | failure |
| [161593307476](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593307476) | 2026-12-28T10:42:27Z | 11 | success |
| [161737860543](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161737860543) | 2026-12-28T13:21:21Z | 11 | failure |
| [161907896876](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896876) | 2026-12-28T18:03:20Z | 11 | failure |
| [162007877153](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877153) | 2026-12-28T20:49:47Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161593307431](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593307431) | 2026-12-28T10:53:06Z | 2 | cancelled |
| [161907896882](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896882) | 2026-12-28T17:47:17Z | 7 | success |
| [161907898004](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907898004) | 2026-12-28T18:20:06Z | 3 | failure |
| [162007877096](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877096) | 2026-12-28T20:33:24Z | 3 | success |
| [162007879312](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007879312) | 2026-12-28T20:42:20Z | 3 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161593307706](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593307706) | 2026-12-28T10:33:08Z | 11 | success |
| [161713341506](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161713341506) | 2026-12-28T12:46:00Z | 11 | cancelled |
| [161907896276](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896276) | 2026-12-28T17:33:24Z | 11 | failure |
| [161907897457](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907897457) | 2026-12-28T18:06:17Z | 11 | failure |
| [162007877150](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877150) | 2026-12-28T20:49:42Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161907897714](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907897714) | 2026-12-28T17:49:27Z | 13 | success |
| [161907898616](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907898616) | 2026-12-28T17:59:59Z | 14 | success |
| [162007877567](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877567) | 2026-12-28T20:25:38Z | 13 | success |
| [162007879214](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007879214) | 2026-12-28T20:39:02Z | 12 | success |
| [162007879512](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007879512) | 2026-12-28T20:53:20Z | 13 | success |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161678124044](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161678124044) | 2026-12-28T12:00:13Z | 20 | cancelled |
| [161907896516](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896516) | 2026-12-28T17:48:37Z | 21 | success |
| [161907898225](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907898225) | 2026-12-28T17:53:20Z | 20 | success |
| [161907898378](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907898378) | 2026-12-28T18:27:53Z | 20 | failure |
| [162007877047](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877047) | 2026-12-28T20:50:35Z | 20 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161593308106](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593308106) | 2026-12-28T10:36:37Z | 18 | success |
| [161678123197](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161678123197) | 2026-12-28T11:30:11Z | 18 | failure |
| [161907896419](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896419) | 2026-12-28T17:45:54Z | 18 | success |
| [161907897749](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907897749) | 2026-12-28T18:10:56Z | 18 | success |
| [162007877100](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877100) | 2026-12-28T20:50:18Z | 17 | failure |

</details>

[Run 238](https://github.com/auppari81/slow-machine-detector/actions/runs/52435712971) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
