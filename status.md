# Slow test machine status

Generated 2026-12-18T14:20:25Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**826 distinct checks in 48 h.** Latest completion 2026-12-18T11:12:13Z. This poll removed 0 repeated job IDs and 462 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 40 | 3 | 1 | 2026-12-18T05:34:27Z |
| wshctr-halobox-b13-01 | Flagged | open | 75 | 5 | 5 | 2026-12-17T15:16:38Z |
| wshctr-halobox-b48-05 | Flagged | open | 18 | 11 | 4 | 2026-12-18T06:20:44Z |
| wshsh11 | Flagged | open | 23 | 21 | 3 | 2026-12-18T08:45:54Z |
| wshsh14 | Flagged | open | 20 | 12 | 3 | 2026-12-18T02:25:51Z |
| wshsh15 | Flagged | open | 27 | 8 | 4 | 2026-12-18T07:35:54Z |
| wshsh16 | Flagged | open | 31 | 12 | 2 | 2026-12-18T11:04:02Z |
| wshsh2 | Flagged | open | 28 | 10 | 2 | 2026-12-18T07:33:20Z |
| wshsh3 | Flagged | open | 15 | 11 | 4 | 2026-12-18T05:54:27Z |
| wshsh4 | Flagged | open | 23 | 11 | 4 | 2026-12-18T06:43:46Z |
| wshsh5 | Flagged | open | 23 | 12 | 2 | 2026-12-18T05:05:34Z |
| wshsh6 | Flagged | open | 21 | 19 | 4 | 2026-12-18T09:33:30Z |
| wshsh8 | Flagged | open | 23 | 17 | 5 | 2026-12-18T10:28:06Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 59 | 1 | 0 | 2026-12-18T11:12:13Z |
| CS-ROC-DT043 | Clear | — | 56 | 1 | 0 | 2026-12-18T05:01:25Z |
| CS-RORDMZ-DT218 | Clear | — | 65 | 0 | 0 | 2026-12-18T07:08:05Z |
| CS-RORDMZ-DT238 | Clear | — | 64 | 0 | 0 | 2026-12-18T07:16:36Z |
| CS-RORDMZ-DT240 | Clear | — | 74 | 0 | 0 | 2026-12-18T10:05:38Z |
| CS-RORDMZ-DT242 | Clear | — | 68 | 1 | 0 | 2026-12-18T09:18:43Z |
| CS-RORDMZ-DT244 | Clear | — | 73 | 0 | 0 | 2026-12-18T09:32:05Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154896458546](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458546) | 2026-12-18T04:28:55Z | 3 | success |
| [154896458931](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458931) | 2026-12-18T04:32:51Z | 2 | success |
| [154896459222](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459222) | 2026-12-18T04:54:19Z | 3 | success |
| [154896459492](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459492) | 2026-12-18T04:56:57Z | 3 | success |
| [154911560178](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154911560178) | 2026-12-18T05:34:27Z | 3 | failure |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154299484811](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154299484811) | 2026-12-17T12:28:35Z | 5 | failure |
| [154302126917](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154302126917) | 2026-12-17T12:32:09Z | 5 | failure |
| [154302128301](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154302128301) | 2026-12-17T12:36:07Z | 5 | failure |
| [154302130316](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154302130316) | 2026-12-17T12:39:41Z | 5 | failure |
| [154418089547](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418089547) | 2026-12-17T15:16:38Z | 5 | failure |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154443658421](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658421) | 2026-12-17T16:54:45Z | 11 | failure |
| [154645007901](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645007901) | 2026-12-17T20:30:15Z | 11 | success |
| [154645009188](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645009188) | 2026-12-17T22:32:40Z | 11 | failure |
| [154752805923](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154752805923) | 2026-12-17T23:46:30Z | 11 | failure |
| [154896458226](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458226) | 2026-12-18T06:20:44Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154671277895](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671277895) | 2026-12-17T21:31:49Z | 21 | success |
| [154671278876](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671278876) | 2026-12-17T22:36:12Z | 21 | failure |
| [154834001660](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154834001660) | 2026-12-18T02:27:55Z | 21 | failure |
| [154896459194](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459194) | 2026-12-18T05:48:01Z | 22 | failure |
| [154964234773](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154964234773) | 2026-12-18T08:45:54Z | 21 | cancelled |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154443658247](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658247) | 2026-12-17T16:13:42Z | 12 | success |
| [154443657750](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443657750) | 2026-12-17T18:16:55Z | 13 | failure |
| [154645009080](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645009080) | 2026-12-17T20:35:38Z | 13 | success |
| [154645009117](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645009117) | 2026-12-17T22:38:42Z | 12 | failure |
| [154834002365](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154834002365) | 2026-12-18T02:25:51Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154671278311](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671278311) | 2026-12-17T23:26:06Z | 7 | failure |
| [154834002601](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154834002601) | 2026-12-18T02:55:38Z | 9 | failure |
| [154896458765](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458765) | 2026-12-18T04:29:57Z | 8 | success |
| [154896458597](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458597) | 2026-12-18T05:03:54Z | 7 | failure |
| [154965414780](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154965414780) | 2026-12-18T07:35:54Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154896458047](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458047) | 2026-12-18T04:26:07Z | 12 | success |
| [154896458588](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458588) | 2026-12-18T04:35:05Z | 12 | success |
| [154896459100](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459100) | 2026-12-18T04:48:41Z | 13 | success |
| [154896459403](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459403) | 2026-12-18T05:52:30Z | 16 | failure |
| [155071438574](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/155071438574) | 2026-12-18T11:04:02Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154671279443](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671279443) | 2026-12-17T21:59:13Z | 10 | success |
| [154896458116](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458116) | 2026-12-18T04:50:58Z | 10 | failure |
| [154896459327](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459327) | 2026-12-18T04:55:05Z | 10 | success |
| [154896459448](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459448) | 2026-12-18T06:17:22Z | 10 | success |
| [154964233455](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154964233455) | 2026-12-18T07:33:20Z | 10 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154645008231](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645008231) | 2026-12-17T21:29:59Z | 11 | failure |
| [154671278831](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671278831) | 2026-12-17T22:02:26Z | 11 | success |
| [154834002374](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154834002374) | 2026-12-18T02:24:16Z | 11 | failure |
| [154896458025](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458025) | 2026-12-18T04:50:58Z | 11 | failure |
| [154896459245](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459245) | 2026-12-18T05:54:27Z | 11 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154645009246](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645009246) | 2026-12-17T21:11:22Z | 10 | failure |
| [154671277728](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671277728) | 2026-12-17T21:25:18Z | 11 | success |
| [154671278456](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671278456) | 2026-12-17T21:58:01Z | 11 | failure |
| [154752807578](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154752807578) | 2026-12-17T23:46:35Z | 11 | failure |
| [154896459005](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459005) | 2026-12-18T06:43:46Z | 10 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154645009966](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645009966) | 2026-12-17T21:16:04Z | 12 | success |
| [154671279192](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671279192) | 2026-12-17T22:40:32Z | 12 | failure |
| [154834002024](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154834002024) | 2026-12-18T02:55:53Z | 12 | failure |
| [154896458743](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458743) | 2026-12-18T04:35:26Z | 12 | success |
| [154896458859](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458859) | 2026-12-18T05:05:34Z | 12 | success |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154752808495](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154752808495) | 2026-12-18T01:17:46Z | 19 | failure |
| [154834001292](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154834001292) | 2026-12-18T02:26:47Z | 19 | failure |
| [154896459483](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459483) | 2026-12-18T05:26:46Z | 20 | failure |
| [154964234799](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154964234799) | 2026-12-18T08:04:09Z | 20 | failure |
| [155016224962](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/155016224962) | 2026-12-18T09:33:30Z | 19 | cancelled |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154645010401](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645010401) | 2026-12-17T22:58:59Z | 16 | failure |
| [154752807457](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154752807457) | 2026-12-18T01:17:42Z | 16 | failure |
| [154896458370](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458370) | 2026-12-18T06:21:38Z | 17 | failure |
| [154964232382](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154964232382) | 2026-12-18T07:34:08Z | 17 | failure |
| [155041058370](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/155041058370) | 2026-12-18T10:28:06Z | 17 | failure |

</details>

[Run 74](https://github.com/auppari81/slow-machine-detector/actions/runs/50307863350) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
