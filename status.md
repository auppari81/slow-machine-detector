# Slow test machine status

Generated 2026-12-17T22:07:37Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**906 distinct checks in 48 h.** Latest completion 2026-12-17T20:38:32Z. This poll removed 85 repeated job IDs and 266 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 48 | 2 | 1 | 2026-12-17T17:04:27Z |
| wshctr-halobox-b13-01 | Flagged | open | 75 | 5 | 5 | 2026-12-17T15:16:38Z |
| wshctr-halobox-b48-05 | Flagged | open | 28 | 11 | 4 | 2026-12-17T16:54:45Z |
| wshsh11 | Flagged | open | 25 | 20 | 5 | 2026-12-17T18:23:14Z |
| wshsh14 | Flagged | open | 24 | 12 | 2 | 2026-12-17T18:16:55Z |
| wshsh15 | Flagged | open | 30 | 8 | 1 | 2026-12-17T19:08:50Z |
| wshsh16 | Flagged | open | 30 | 12 | 2 | 2026-12-17T19:32:13Z |
| wshsh2 | Flagged | open | 31 | 10 | 1 | 2026-12-17T18:00:48Z |
| wshsh3 | Flagged | open | 21 | 11 | 5 | 2026-12-17T18:24:13Z |
| wshsh4 | Flagged | open | 32 | 10 | 3 | 2026-12-17T20:38:32Z |
| wshsh5 | Flagged | open | 24 | 12 | 1 | 2026-12-17T17:47:37Z |
| wshsh6 | Flagged | open | 25 | 19 | 1 | 2026-12-17T16:01:06Z |
| wshsh8 | Flagged | open | 23 | 16 | 3 | 2026-12-17T17:17:41Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 63 | 1 | 0 | 2026-12-17T16:49:41Z |
| CS-ROC-DT043 | Clear | — | 65 | 1 | 1 | 2026-12-17T17:56:45Z |
| CS-RORDMZ-DT218 | Clear | — | 75 | 0 | 0 | 2026-12-17T18:37:18Z |
| CS-RORDMZ-DT238 | Clear | — | 73 | 0 | 0 | 2026-12-17T17:55:47Z |
| CS-RORDMZ-DT240 | Clear | — | 76 | 0 | 0 | 2026-12-17T17:54:03Z |
| CS-RORDMZ-DT242 | Clear | — | 69 | 1 | 0 | 2026-12-17T18:45:00Z |
| CS-RORDMZ-DT244 | Clear | — | 69 | 0 | 0 | 2026-12-17T17:55:19Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154418090675](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418090675) | 2026-12-17T15:43:38Z | 2 | failure |
| [154418090721](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418090721) | 2026-12-17T15:44:46Z | 2 | success |
| [154443656700](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443656700) | 2026-12-17T15:57:08Z | 2 | success |
| [154443657820](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443657820) | 2026-12-17T16:17:58Z | 2 | success |
| [154443657704](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443657704) | 2026-12-17T17:04:27Z | 3 | success |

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
| [154117252650](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252650) | 2026-12-17T08:35:13Z | 10 | success |
| [154226347106](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226347106) | 2026-12-17T11:25:14Z | 11 | failure |
| [154418090219](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418090219) | 2026-12-17T15:46:56Z | 11 | failure |
| [154443656788](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443656788) | 2026-12-17T16:21:40Z | 12 | failure |
| [154443658421](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658421) | 2026-12-17T16:54:45Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154120488578](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120488578) | 2026-12-17T08:19:01Z | 20 | failure |
| [154226346476](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226346476) | 2026-12-17T10:56:39Z | 21 | failure |
| [154252621500](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154252621500) | 2026-12-17T11:39:23Z | 20 | failure |
| [154418090572](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418090572) | 2026-12-17T16:18:35Z | 20 | failure |
| [154443658114](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658114) | 2026-12-17T18:23:14Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154418090870](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418090870) | 2026-12-17T15:23:14Z | 12 | success |
| [154418090244](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418090244) | 2026-12-17T15:56:25Z | 12 | failure |
| [154443657561](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443657561) | 2026-12-17T16:00:07Z | 12 | success |
| [154443658247](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658247) | 2026-12-17T16:13:42Z | 12 | success |
| [154443657750](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443657750) | 2026-12-17T18:16:55Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154418090215](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418090215) | 2026-12-17T15:31:29Z | 8 | success |
| [154418090630](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418090630) | 2026-12-17T15:38:56Z | 7 | success |
| [154418091171](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418091171) | 2026-12-17T16:11:51Z | 7 | failure |
| [154443658839](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658839) | 2026-12-17T17:01:17Z | 8 | success |
| [154532470488](https://github.com/ROCm/TheRock/actions/runs/50105414790/job/154532470488) | 2026-12-17T19:08:50Z | 8 | success |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154418090660](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418090660) | 2026-12-17T15:43:59Z | 12 | success |
| [154433534086](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154433534086) | 2026-12-17T15:47:51Z | 12 | success |
| [154443656976](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443656976) | 2026-12-17T16:18:01Z | 12 | success |
| [154447246596](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154447246596) | 2026-12-17T18:22:25Z | 12 | failure |
| [154561560041](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154561560041) | 2026-12-17T19:32:13Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154418090119](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418090119) | 2026-12-17T15:47:51Z | 10 | failure |
| [154443656596](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443656596) | 2026-12-17T15:52:22Z | 14 | success |
| [154443658388](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658388) | 2026-12-17T16:35:25Z | 10 | success |
| [154443658992](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658992) | 2026-12-17T16:39:10Z | 10 | success |
| [154443659294](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443659294) | 2026-12-17T18:00:48Z | 11 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154034866173](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034866173) | 2026-12-17T05:06:10Z | 11 | failure |
| [154117252782](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252782) | 2026-12-17T07:42:14Z | 12 | failure |
| [154120488563](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120488563) | 2026-12-17T08:16:26Z | 11 | failure |
| [154443656932](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443656932) | 2026-12-17T16:21:25Z | 11 | failure |
| [154443657992](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443657992) | 2026-12-17T18:24:13Z | 11 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154289845293](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154289845293) | 2026-12-17T12:53:23Z | 10 | failure |
| [154443656561](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443656561) | 2026-12-17T16:18:36Z | 10 | success |
| [154447246195](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154447246195) | 2026-12-17T17:22:25Z | 11 | failure |
| [154532470435](https://github.com/ROCm/TheRock/actions/runs/50105414790/job/154532470435) | 2026-12-17T19:20:08Z | 10 | success |
| [154608821940](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154608821940) | 2026-12-17T20:38:32Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154418090633](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418090633) | 2026-12-17T15:44:33Z | 12 | success |
| [154443656530](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443656530) | 2026-12-17T16:23:29Z | 12 | failure |
| [154443658527](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658527) | 2026-12-17T16:32:35Z | 12 | success |
| [154443658857](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658857) | 2026-12-17T16:56:57Z | 12 | success |
| [154530099345](https://github.com/ROCm/TheRock/actions/runs/50105414790/job/154530099345) | 2026-12-17T17:47:37Z | 11 | success |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154252622253](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154252622253) | 2026-12-17T12:20:44Z | 18 | cancelled |
| [154299483464](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154299483464) | 2026-12-17T12:59:56Z | 18 | failure |
| [154418090589](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418090589) | 2026-12-17T15:33:32Z | 19 | success |
| [154418091346](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418091346) | 2026-12-17T15:44:53Z | 20 | success |
| [154443656990](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443656990) | 2026-12-17T16:01:06Z | 19 | success |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154299484472](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154299484472) | 2026-12-17T14:29:53Z | 16 | failure |
| [154418090539](https://github.com/ROCm/TheRock/actions/runs/50059187562/job/154418090539) | 2026-12-17T16:18:04Z | 16 | failure |
| [154443657803](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443657803) | 2026-12-17T16:30:28Z | 17 | success |
| [154443658882](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443658882) | 2026-12-17T16:44:02Z | 16 | success |
| [154443659250](https://github.com/ROCm/TheRock/actions/runs/50064809797/job/154443659250) | 2026-12-17T17:17:41Z | 17 | failure |

</details>

[Run 63](https://github.com/auppari81/slow-machine-detector/actions/runs/50164629349) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
