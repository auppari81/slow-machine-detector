# Slow test machine status

Generated 2026-12-29T05:20:58Z

**13 flagged** · 7 clear · 8 stale · 0 with insufficient data

**367 distinct checks in 48 h.** Latest completion 2026-12-29T04:14:20Z. This poll removed 122 repeated job IDs and 439 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 13 | 5 | 0 | 2026-12-29T00:27:24Z |
| wshctr-halobox-b48-05 | Flagged | open | 11 | 11 | 0 | 2026-12-29T01:19:45Z |
| wshsh1 | Flagged | open | 28 | 6 | 0 | 2026-12-29T03:49:13Z |
| wshsh11 | Flagged | open | 9 | 22 | 1 | 2026-12-28T21:38:20Z |
| wshsh14 | Flagged | open | 11 | 12 | 2 | 2026-12-28T21:46:39Z |
| wshsh15 | Flagged | open | 8 | 8 | 2 | 2026-12-28T22:03:39Z |
| wshsh16 | Flagged | open | 13 | 13 | 4 | 2026-12-29T04:05:20Z |
| wshsh2 | Flagged | open | 8 | 11 | 4 | 2026-12-28T23:03:50Z |
| wshsh3 | Flagged | open | 16 | 3 | 1 | 2026-12-29T04:10:12Z |
| wshsh4 | Flagged | open | 12 | 11 | 4 | 2026-12-28T21:48:39Z |
| wshsh5 | Flagged | open | 16 | 13 | 3 | 2026-12-29T02:34:38Z |
| wshsh6 | Flagged | open | 11 | 20 | 4 | 2026-12-29T01:56:27Z |
| wshsh8 | Flagged | open | 13 | 18 | 1 | 2026-12-29T02:00:21Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshctr-halobox-b13-01 | Stale | open | 0 | 5 | 1 | 2026-12-26T10:47:09Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 28 | 0 | 0 | 2026-12-29T04:08:42Z |
| CS-ROC-DT043 | Clear | — | 29 | 0 | 0 | 2026-12-29T04:14:20Z |
| CS-RORDMZ-DT218 | Clear | — | 33 | 0 | 0 | 2026-12-29T00:13:04Z |
| CS-RORDMZ-DT238 | Clear | — | 27 | 1 | 0 | 2026-12-29T03:48:29Z |
| CS-RORDMZ-DT240 | Clear | — | 26 | 1 | 0 | 2026-12-29T03:52:20Z |
| CS-RORDMZ-DT242 | Clear | — | 29 | 1 | 0 | 2026-12-29T04:03:02Z |
| CS-RORDMZ-DT244 | Clear | — | 26 | 0 | 0 | 2026-12-29T03:43:34Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162007878429](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007878429) | 2026-12-28T20:38:53Z | 4 | success |
| [162007879398](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007879398) | 2026-12-28T21:02:23Z | 4 | success |
| [162033351769](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351769) | 2026-12-28T21:24:22Z | 5 | success |
| [162033352870](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352870) | 2026-12-28T21:57:54Z | 5 | success |
| [162132976298](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162132976298) | 2026-12-29T00:27:24Z | 6 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162033350599](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033350599) | 2026-12-28T21:02:48Z | 11 | success |
| [162033351932](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351932) | 2026-12-28T21:06:23Z | 11 | success |
| [162033352496](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352496) | 2026-12-28T21:19:41Z | 11 | success |
| [162033352941](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352941) | 2026-12-28T21:51:19Z | 11 | success |
| [162132977735](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162132977735) | 2026-12-29T01:19:45Z | 11 | cancelled |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162033351835](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351835) | 2026-12-28T21:12:05Z | 6 | success |
| [162033352610](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352610) | 2026-12-28T21:18:33Z | 6 | success |
| [162033352634](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352634) | 2026-12-28T21:30:10Z | 6 | success |
| [162033353171](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033353171) | 2026-12-28T21:50:48Z | 6 | success |
| [162220407850](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162220407850) | 2026-12-29T03:49:13Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162007877458](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877458) | 2026-12-28T20:28:49Z | 22 | success |
| [162007878445](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007878445) | 2026-12-28T20:39:48Z | 22 | success |
| [162007879450](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007879450) | 2026-12-28T21:01:23Z | 24 | success |
| [162033352034](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352034) | 2026-12-28T21:21:41Z | 22 | failure |
| [162033352750](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352750) | 2026-12-28T21:38:20Z | 22 | success |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161907896600](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896600) | 2026-12-28T17:33:10Z | 12 | success |
| [161907897342](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907897342) | 2026-12-28T18:06:42Z | 13 | failure |
| [162005967231](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162005967231) | 2026-12-28T20:16:24Z | 13 | success |
| [162007877576](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877576) | 2026-12-28T21:19:56Z | 12 | failure |
| [162033352856](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352856) | 2026-12-28T21:46:39Z | 12 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161678122591](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161678122591) | 2026-12-28T11:25:22Z | 8 | success |
| [161907896590](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896590) | 2026-12-28T17:43:43Z | 8 | success |
| [161907897698](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907897698) | 2026-12-28T18:52:03Z | 8 | success |
| [162007877673](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877673) | 2026-12-28T20:49:43Z | 8 | failure |
| [162033350909](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033350909) | 2026-12-28T22:03:39Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161907897826](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907897826) | 2026-12-28T18:39:37Z | 13 | failure |
| [162007877196](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877196) | 2026-12-28T20:31:46Z | 13 | success |
| [162007879048](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007879048) | 2026-12-28T21:34:52Z | 13 | failure |
| [162132976470](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162132976470) | 2026-12-29T00:40:52Z | 13 | failure |
| [162185954952](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162185954952) | 2026-12-29T04:05:20Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161737860543](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161737860543) | 2026-12-28T13:21:21Z | 11 | failure |
| [161907896876](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896876) | 2026-12-28T18:03:20Z | 11 | failure |
| [162007877153](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877153) | 2026-12-28T20:49:47Z | 11 | failure |
| [162029884954](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162029884954) | 2026-12-28T21:00:22Z | 15 | success |
| [162033351990](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351990) | 2026-12-28T23:03:50Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162033351494](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351494) | 2026-12-28T21:17:20Z | 3 | success |
| [162033352623](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352623) | 2026-12-28T21:28:49Z | 3 | success |
| [162033353191](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033353191) | 2026-12-28T22:01:09Z | 3 | success |
| [162168221212](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162168221212) | 2026-12-29T01:56:01Z | 3 | success |
| [162220066474](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/162220066474) | 2026-12-29T04:10:12Z | 3 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161907896276](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896276) | 2026-12-28T17:33:24Z | 11 | failure |
| [161907897457](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907897457) | 2026-12-28T18:06:17Z | 11 | failure |
| [162007877150](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877150) | 2026-12-28T20:49:42Z | 11 | failure |
| [162033351793](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351793) | 2026-12-28T21:09:25Z | 15 | success |
| [162033352524](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352524) | 2026-12-28T21:48:39Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162007879214](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007879214) | 2026-12-28T20:39:02Z | 12 | success |
| [162007879512](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007879512) | 2026-12-28T20:53:20Z | 13 | success |
| [162033351505](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351505) | 2026-12-28T21:34:07Z | 12 | failure |
| [162033353585](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033353585) | 2026-12-28T22:08:06Z | 13 | failure |
| [162185954784](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162185954784) | 2026-12-29T02:34:38Z | 13 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161907898225](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907898225) | 2026-12-28T17:53:20Z | 20 | success |
| [161907898378](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907898378) | 2026-12-28T18:27:53Z | 20 | failure |
| [162007877047](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877047) | 2026-12-28T20:50:35Z | 20 | failure |
| [162033351632](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351632) | 2026-12-28T23:04:21Z | 22 | failure |
| [162168222238](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162168222238) | 2026-12-29T01:56:27Z | 20 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162007877100](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877100) | 2026-12-28T20:50:18Z | 17 | failure |
| [162033351905](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351905) | 2026-12-28T21:11:46Z | 18 | success |
| [162033352630](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352630) | 2026-12-28T21:46:14Z | 17 | success |
| [162132977328](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162132977328) | 2026-12-29T01:20:07Z | 20 | cancelled |
| [162168223756](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162168223756) | 2026-12-29T02:00:21Z | 18 | cancelled |

</details>

[Run 240](https://github.com/auppari81/slow-machine-detector/actions/runs/52451341805) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
