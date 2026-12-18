# Slow test machine status

Generated 2026-12-18T00:13:27Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**1,010 distinct checks in 48 h.** Latest completion 2026-12-17T23:26:06Z. This poll removed 94 repeated job IDs and 325 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 52 | 3 | 3 | 2026-12-17T21:57:40Z |
| wshctr-halobox-b13-01 | Flagged | open | 75 | 5 | 5 | 2026-12-17T15:16:38Z |
| wshctr-halobox-b48-05 | Flagged | open | 29 | 11 | 4 | 2026-12-17T22:32:40Z |
| wshsh11 | Flagged | open | 29 | 21 | 3 | 2026-12-17T22:36:12Z |
| wshsh14 | Flagged | open | 26 | 12 | 2 | 2026-12-17T22:38:42Z |
| wshsh15 | Flagged | open | 34 | 7 | 1 | 2026-12-17T23:26:06Z |
| wshsh16 | Flagged | open | 33 | 12 | 4 | 2026-12-17T22:18:29Z |
| wshsh2 | Flagged | open | 31 | 10 | 0 | 2026-12-17T21:59:13Z |
| wshsh3 | Flagged | open | 23 | 11 | 4 | 2026-12-17T22:02:26Z |
| wshsh4 | Flagged | open | 35 | 11 | 3 | 2026-12-17T21:58:01Z |
| wshsh5 | Flagged | open | 28 | 12 | 1 | 2026-12-17T22:40:32Z |
| wshsh6 | Flagged | open | 27 | 19 | 2 | 2026-12-17T21:56:10Z |
| wshsh8 | Flagged | open | 26 | 17 | 2 | 2026-12-17T22:58:59Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 74 | 0 | 0 | 2026-12-17T21:55:07Z |
| CS-ROC-DT043 | Clear | — | 73 | 1 | 0 | 2026-12-17T21:56:44Z |
| CS-RORDMZ-DT218 | Clear | — | 82 | 1 | 0 | 2026-12-17T21:55:09Z |
| CS-RORDMZ-DT238 | Clear | — | 78 | 0 | 0 | 2026-12-17T21:54:57Z |
| CS-RORDMZ-DT240 | Clear | — | 90 | 0 | 0 | 2026-12-17T22:17:36Z |
| CS-RORDMZ-DT242 | Clear | — | 82 | 1 | 0 | 2026-12-17T22:04:32Z |
| CS-RORDMZ-DT244 | Clear | — | 83 | 0 | 0 | 2026-12-17T21:54:08Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154443657704](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443657704) | 2026-12-17T17:04:27Z | 3 | success |
| [154645009191](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645009191) | 2026-12-17T20:46:29Z | 2 | success |
| [154645010024](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645010024) | 2026-12-17T21:17:54Z | 3 | failure |
| [154671277135](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671277135) | 2026-12-17T21:41:12Z | 2 | failure |
| [154671279580](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671279580) | 2026-12-17T21:57:40Z | 3 | failure |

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
| [154418090219](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418090219) | 2026-12-17T15:46:56Z | 11 | failure |
| [154443656788](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443656788) | 2026-12-17T16:21:40Z | 12 | failure |
| [154443658421](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658421) | 2026-12-17T16:54:45Z | 11 | failure |
| [154645007901](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645007901) | 2026-12-17T20:30:15Z | 11 | success |
| [154645009188](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645009188) | 2026-12-17T22:32:40Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154443658114](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658114) | 2026-12-17T18:23:14Z | 21 | failure |
| [154645007824](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645007824) | 2026-12-17T20:31:50Z | 21 | success |
| [154645008976](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645008976) | 2026-12-17T21:06:18Z | 23 | failure |
| [154671277895](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671277895) | 2026-12-17T21:31:49Z | 21 | success |
| [154671278876](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671278876) | 2026-12-17T22:36:12Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154443657561](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443657561) | 2026-12-17T16:00:07Z | 12 | success |
| [154443658247](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658247) | 2026-12-17T16:13:42Z | 12 | success |
| [154443657750](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443657750) | 2026-12-17T18:16:55Z | 13 | failure |
| [154645009080](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645009080) | 2026-12-17T20:35:38Z | 13 | success |
| [154645009117](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645009117) | 2026-12-17T22:38:42Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154532470488](https://github.com/ROCm/TheRock/actions/runs/50105414790/job/154532470488) | 2026-12-17T19:08:50Z | 8 | success |
| [154645008210](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645008210) | 2026-12-17T20:47:37Z | 7 | success |
| [154645009856](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645009856) | 2026-12-17T21:01:01Z | 7 | success |
| [154645010940](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645010940) | 2026-12-17T21:04:42Z | 7 | success |
| [154671278311](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671278311) | 2026-12-17T23:26:06Z | 7 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154447246596](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154447246596) | 2026-12-17T18:22:25Z | 12 | failure |
| [154561560041](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154561560041) | 2026-12-17T19:32:13Z | 12 | failure |
| [154645008469](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645008469) | 2026-12-17T21:29:54Z | 12 | failure |
| [154671278998](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671278998) | 2026-12-17T21:45:12Z | 12 | success |
| [154671279476](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671279476) | 2026-12-17T22:18:29Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154443658388](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658388) | 2026-12-17T16:35:25Z | 10 | success |
| [154443658992](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658992) | 2026-12-17T16:39:10Z | 10 | success |
| [154443659294](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443659294) | 2026-12-17T18:00:48Z | 11 | success |
| [154645008960](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645008960) | 2026-12-17T21:49:48Z | 10 | success |
| [154671279443](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671279443) | 2026-12-17T21:59:13Z | 10 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154120488563](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120488563) | 2026-12-17T08:16:26Z | 11 | failure |
| [154443656932](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443656932) | 2026-12-17T16:21:25Z | 11 | failure |
| [154443657992](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443657992) | 2026-12-17T18:24:13Z | 11 | failure |
| [154645008231](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645008231) | 2026-12-17T21:29:59Z | 11 | failure |
| [154671278831](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671278831) | 2026-12-17T22:02:26Z | 11 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154532470435](https://github.com/ROCm/TheRock/actions/runs/50105414790/job/154532470435) | 2026-12-17T19:20:08Z | 10 | success |
| [154608821940](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154608821940) | 2026-12-17T20:38:32Z | 11 | failure |
| [154645009246](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645009246) | 2026-12-17T21:11:22Z | 10 | failure |
| [154671277728](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671277728) | 2026-12-17T21:25:18Z | 11 | success |
| [154671278456](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671278456) | 2026-12-17T21:58:01Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154530099345](https://github.com/ROCm/TheRock/actions/runs/50105414790/job/154530099345) | 2026-12-17T17:47:37Z | 11 | success |
| [154645009019](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645009019) | 2026-12-17T20:37:17Z | 12 | success |
| [154645009737](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645009737) | 2026-12-17T20:51:30Z | 12 | success |
| [154645009966](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645009966) | 2026-12-17T21:16:04Z | 12 | success |
| [154671279192](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671279192) | 2026-12-17T22:40:32Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154418091346](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418091346) | 2026-12-17T15:44:53Z | 20 | success |
| [154443656990](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443656990) | 2026-12-17T16:01:06Z | 19 | success |
| [154645008628](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645008628) | 2026-12-17T21:31:07Z | 19 | failure |
| [154671278568](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671278568) | 2026-12-17T21:36:46Z | 19 | success |
| [154671279115](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154671279115) | 2026-12-17T21:56:10Z | 22 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154443658882](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658882) | 2026-12-17T16:44:02Z | 16 | success |
| [154443659250](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443659250) | 2026-12-17T17:17:41Z | 17 | failure |
| [154645008194](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645008194) | 2026-12-17T20:32:34Z | 17 | success |
| [154645008853](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645008853) | 2026-12-17T20:54:15Z | 17 | success |
| [154645010401](https://github.com/ROCm/TheRock/actions/runs/50127594875/job/154645010401) | 2026-12-17T22:58:59Z | 16 | failure |

</details>

[Run 65](https://github.com/auppari81/slow-machine-detector/actions/runs/50185654423) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
