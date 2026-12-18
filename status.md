# Slow test machine status

Generated 2026-12-18T22:41:57Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**724 distinct checks in 48 h.** Latest completion 2026-12-18T20:39:13Z. This poll removed 77 repeated job IDs and 642 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 30 | 3 | 1 | 2026-12-18T19:41:20Z |
| wshctr-halobox-b13-01 | Flagged | open | 50 | 5 | 1 | 2026-12-18T19:45:04Z |
| wshctr-halobox-b48-05 | Flagged | open | 13 | 11 | 4 | 2026-12-18T20:39:13Z |
| wshsh11 | Flagged | open | 21 | 21 | 3 | 2026-12-18T19:27:02Z |
| wshsh14 | Flagged | open | 22 | 12 | 2 | 2026-12-18T20:36:07Z |
| wshsh15 | Flagged | open | 29 | 7 | 2 | 2026-12-18T19:51:48Z |
| wshsh16 | Flagged | open | 26 | 12 | 5 | 2026-12-18T19:49:14Z |
| wshsh2 | Flagged | open | 26 | 10 | 2 | 2026-12-18T19:37:39Z |
| wshsh3 | Flagged | open | 15 | 11 | 4 | 2026-12-18T19:47:40Z |
| wshsh4 | Flagged | open | 22 | 10 | 2 | 2026-12-18T19:29:25Z |
| wshsh5 | Flagged | open | 23 | 12 | 2 | 2026-12-18T20:36:34Z |
| wshsh6 | Flagged | open | 23 | 20 | 2 | 2026-12-18T19:25:40Z |
| wshsh8 | Flagged | open | 19 | 17 | 5 | 2026-12-18T19:47:34Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 54 | 1 | 0 | 2026-12-18T19:43:08Z |
| CS-ROC-DT043 | Clear | — | 46 | 1 | 0 | 2026-12-18T19:45:47Z |
| CS-RORDMZ-DT218 | Clear | — | 57 | 0 | 0 | 2026-12-18T19:35:46Z |
| CS-RORDMZ-DT238 | Clear | — | 54 | 0 | 0 | 2026-12-18T19:39:28Z |
| CS-RORDMZ-DT240 | Clear | — | 65 | 0 | 0 | 2026-12-18T19:25:41Z |
| CS-RORDMZ-DT242 | Clear | — | 65 | 1 | 0 | 2026-12-18T19:35:02Z |
| CS-RORDMZ-DT244 | Clear | — | 64 | 1 | 0 | 2026-12-18T19:28:00Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154896458931](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458931) | 2026-12-18T04:32:51Z | 2 | success |
| [154896459222](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459222) | 2026-12-18T04:54:19Z | 3 | success |
| [154896459492](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459492) | 2026-12-18T04:56:57Z | 3 | success |
| [154911560178](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154911560178) | 2026-12-18T05:34:27Z | 3 | failure |
| [155369073936](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369073936) | 2026-12-18T19:41:20Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155369073484](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369073484) | 2026-12-18T19:00:50Z | 5 | success |
| [155369074091](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074091) | 2026-12-18T19:10:53Z | 5 | success |
| [155369074044](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074044) | 2026-12-18T19:19:37Z | 5 | failure |
| [155369074866](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074866) | 2026-12-18T19:24:22Z | 6 | success |
| [155369074978](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074978) | 2026-12-18T19:45:04Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154645009188](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645009188) | 2026-12-17T22:32:40Z | 11 | failure |
| [154752805923](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154752805923) | 2026-12-17T23:46:30Z | 11 | failure |
| [154896458226](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458226) | 2026-12-18T06:20:44Z | 11 | failure |
| [155344983650](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983650) | 2026-12-18T18:34:56Z | 11 | success |
| [155344984263](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984263) | 2026-12-18T20:39:13Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154834001660](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154834001660) | 2026-12-18T02:27:55Z | 21 | failure |
| [154896459194](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459194) | 2026-12-18T05:48:01Z | 22 | failure |
| [154964234773](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154964234773) | 2026-12-18T08:45:54Z | 21 | cancelled |
| [155344984249](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984249) | 2026-12-18T19:08:18Z | 21 | failure |
| [155369074144](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074144) | 2026-12-18T19:27:02Z | 21 | success |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154834002365](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154834002365) | 2026-12-18T02:25:51Z | 12 | failure |
| [155344983240](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983240) | 2026-12-18T18:11:48Z | 12 | success |
| [155344984288](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984288) | 2026-12-18T18:21:22Z | 12 | success |
| [155344984626](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984626) | 2026-12-18T18:32:02Z | 12 | success |
| [155344984318](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984318) | 2026-12-18T20:36:07Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155344983998](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983998) | 2026-12-18T18:36:25Z | 7 | failure |
| [155355120795](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155355120795) | 2026-12-18T18:39:30Z | 7 | success |
| [155369073318](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369073318) | 2026-12-18T18:47:48Z | 8 | success |
| [155369073467](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369073467) | 2026-12-18T19:18:58Z | 7 | success |
| [155369074447](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074447) | 2026-12-18T19:51:48Z | 7 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154896459403](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459403) | 2026-12-18T05:52:30Z | 16 | failure |
| [155071438574](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/155071438574) | 2026-12-18T11:04:02Z | 12 | failure |
| [155344983724](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983724) | 2026-12-18T18:36:01Z | 12 | failure |
| [155344984347](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984347) | 2026-12-18T19:15:22Z | 12 | failure |
| [155369074422](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074422) | 2026-12-18T19:49:14Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154896459448](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459448) | 2026-12-18T06:17:22Z | 10 | success |
| [154964233455](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154964233455) | 2026-12-18T07:33:20Z | 10 | failure |
| [155344983451](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983451) | 2026-12-18T18:06:10Z | 10 | success |
| [155344983855](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983855) | 2026-12-18T19:10:40Z | 11 | failure |
| [155369074258](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074258) | 2026-12-18T19:37:39Z | 10 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154896459245](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459245) | 2026-12-18T05:54:27Z | 11 | failure |
| [155344983648](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983648) | 2026-12-18T18:07:01Z | 10 | success |
| [155344984006](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984006) | 2026-12-18T18:40:55Z | 11 | failure |
| [155369073365](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369073365) | 2026-12-18T19:14:13Z | 11 | failure |
| [155369074879](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074879) | 2026-12-18T19:47:40Z | 11 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154896459005](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896459005) | 2026-12-18T06:43:46Z | 10 | failure |
| [155344983402](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983402) | 2026-12-18T18:11:29Z | 12 | success |
| [155344984082](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984082) | 2026-12-18T18:45:18Z | 10 | failure |
| [155369074156](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074156) | 2026-12-18T19:19:51Z | 11 | success |
| [155369074434](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074434) | 2026-12-18T19:29:25Z | 10 | success |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154834002024](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154834002024) | 2026-12-18T02:55:53Z | 12 | failure |
| [154896458743](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458743) | 2026-12-18T04:35:26Z | 12 | success |
| [154896458859](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458859) | 2026-12-18T05:05:34Z | 12 | success |
| [155344983552](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983552) | 2026-12-18T18:32:19Z | 16 | success |
| [155344984252](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984252) | 2026-12-18T20:36:34Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155341237467](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155341237467) | 2026-12-18T18:01:55Z | 20 | success |
| [155344983806](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983806) | 2026-12-18T18:08:55Z | 20 | success |
| [155344984098](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984098) | 2026-12-18T18:44:36Z | 20 | failure |
| [155369073451](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369073451) | 2026-12-18T19:19:57Z | 20 | failure |
| [155369074871](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074871) | 2026-12-18T19:25:40Z | 20 | success |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154896458370](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154896458370) | 2026-12-18T06:21:38Z | 17 | failure |
| [154964232382](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/154964232382) | 2026-12-18T07:34:08Z | 17 | failure |
| [155041058370](https://github.com/ROCm/TheRock/actions/runs/50208064554/job/155041058370) | 2026-12-18T10:28:06Z | 17 | failure |
| [155344983649](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983649) | 2026-12-18T18:36:57Z | 17 | failure |
| [155369074765](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074765) | 2026-12-18T19:47:34Z | 17 | failure |

</details>

[Run 80](https://github.com/auppari81/slow-machine-detector/actions/runs/50394906409) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
