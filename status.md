# Slow test machine status

Generated 2026-12-19T05:53:45Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**713 distinct checks in 48 h.** Latest completion 2026-12-19T05:13:05Z. This poll removed 59 repeated job IDs and 52 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 29 | 4 | 1 | 2026-12-19T01:27:39Z |
| wshctr-halobox-b13-01 | Flagged | open | 38 | 6 | 0 | 2026-12-19T01:26:11Z |
| wshctr-halobox-b48-05 | Flagged | open | 15 | 11 | 2 | 2026-12-19T01:31:41Z |
| wshsh11 | Flagged | open | 20 | 21 | 2 | 2026-12-19T01:35:35Z |
| wshsh14 | Flagged | open | 24 | 12 | 1 | 2026-12-19T01:31:12Z |
| wshsh15 | Flagged | open | 31 | 7 | 2 | 2026-12-19T03:44:32Z |
| wshsh16 | Flagged | open | 28 | 12 | 4 | 2026-12-19T01:26:28Z |
| wshsh2 | Flagged | open | 23 | 10 | 1 | 2026-12-19T05:13:05Z |
| wshsh3 | Flagged | open | 19 | 11 | 4 | 2026-12-19T03:44:21Z |
| wshsh4 | Flagged | open | 26 | 10 | 1 | 2026-12-19T03:44:22Z |
| wshsh5 | Flagged | open | 23 | 12 | 3 | 2026-12-19T01:55:51Z |
| wshsh6 | Flagged | open | 24 | 20 | 3 | 2026-12-19T03:45:26Z |
| wshsh8 | Flagged | open | 21 | 17 | 4 | 2026-12-19T01:51:20Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 54 | 1 | 0 | 2026-12-19T03:21:53Z |
| CS-ROC-DT043 | Clear | — | 40 | 1 | 0 | 2026-12-18T19:45:47Z |
| CS-RORDMZ-DT218 | Clear | — | 57 | 0 | 0 | 2026-12-19T01:27:27Z |
| CS-RORDMZ-DT238 | Clear | — | 54 | 0 | 0 | 2026-12-19T01:18:28Z |
| CS-RORDMZ-DT240 | Clear | — | 65 | 0 | 0 | 2026-12-19T01:25:55Z |
| CS-RORDMZ-DT242 | Clear | — | 61 | 1 | 0 | 2026-12-19T03:14:45Z |
| CS-RORDMZ-DT244 | Clear | — | 61 | 0 | 0 | 2026-12-19T03:13:34Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154911560178](https://github.com/ROCm/TheRock/actions/runs/50133779708/job/154911560178) | 2026-12-18T05:34:27Z | 3 | failure |
| [155186258639](https://github.com/ROCm/TheRock/actions/runs/50292282163/job/155186258639) | 2026-12-18T14:43:13Z | 4 | success |
| [155368128373](https://github.com/ROCm/TheRock/actions/runs/50292282163/job/155368128373) | 2026-12-18T18:55:19Z | 7 | success |
| [155369073936](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369073936) | 2026-12-18T19:41:20Z | 3 | success |
| [155581364335](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364335) | 2026-12-19T01:27:39Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155369074866](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074866) | 2026-12-18T19:24:22Z | 6 | success |
| [155369074978](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074978) | 2026-12-18T19:45:04Z | 5 | success |
| [155581364193](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364193) | 2026-12-19T01:19:41Z | 6 | success |
| [155581364615](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364615) | 2026-12-19T01:23:20Z | 5 | success |
| [155581364350](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364350) | 2026-12-19T01:26:11Z | 6 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155302457672](https://github.com/ROCm/TheRock/actions/runs/50292282163/job/155302457672) | 2026-12-18T17:30:02Z | 11 | failure |
| [155344983650](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983650) | 2026-12-18T18:34:56Z | 11 | success |
| [155344984263](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984263) | 2026-12-18T20:39:13Z | 11 | failure |
| [155581364064](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364064) | 2026-12-19T01:22:34Z | 11 | success |
| [155581364553](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364553) | 2026-12-19T01:31:41Z | 11 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155186258760](https://github.com/ROCm/TheRock/actions/runs/50292282163/job/155186258760) | 2026-12-18T14:57:29Z | 23 | failure |
| [155302458851](https://github.com/ROCm/TheRock/actions/runs/50292282163/job/155302458851) | 2026-12-18T18:33:01Z | 21 | cancelled |
| [155344984249](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984249) | 2026-12-18T19:08:18Z | 21 | failure |
| [155369074144](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074144) | 2026-12-18T19:27:02Z | 21 | success |
| [155581364311](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364311) | 2026-12-19T01:35:35Z | 21 | success |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155344983240](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983240) | 2026-12-18T18:11:48Z | 12 | success |
| [155344984288](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984288) | 2026-12-18T18:21:22Z | 12 | success |
| [155344984626](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984626) | 2026-12-18T18:32:02Z | 12 | success |
| [155344984318](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984318) | 2026-12-18T20:36:07Z | 12 | failure |
| [155581364199](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364199) | 2026-12-19T01:31:12Z | 12 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155369073467](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369073467) | 2026-12-18T19:18:58Z | 7 | success |
| [155369074447](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074447) | 2026-12-18T19:51:48Z | 7 | failure |
| [155581364135](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364135) | 2026-12-19T01:21:22Z | 7 | success |
| [155581364624](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364624) | 2026-12-19T01:26:36Z | 8 | success |
| [155620522542](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155620522542) | 2026-12-19T03:44:32Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155302458946](https://github.com/ROCm/TheRock/actions/runs/50292282163/job/155302458946) | 2026-12-18T17:30:31Z | 12 | failure |
| [155344983724](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983724) | 2026-12-18T18:36:01Z | 12 | failure |
| [155344984347](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984347) | 2026-12-18T19:15:22Z | 12 | failure |
| [155369074422](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074422) | 2026-12-18T19:49:14Z | 12 | failure |
| [155581364272](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364272) | 2026-12-19T01:26:28Z | 12 | success |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155344983855](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983855) | 2026-12-18T19:10:40Z | 11 | failure |
| [155369074258](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074258) | 2026-12-18T19:37:39Z | 10 | success |
| [155581364476](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364476) | 2026-12-19T01:21:30Z | 11 | success |
| [155581364668](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364668) | 2026-12-19T01:39:55Z | 10 | success |
| [155620521838](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155620521838) | 2026-12-19T05:13:05Z | 10 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155369073365](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369073365) | 2026-12-18T19:14:13Z | 11 | failure |
| [155369074879](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074879) | 2026-12-18T19:47:40Z | 11 | failure |
| [155581364304](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364304) | 2026-12-19T01:21:39Z | 12 | success |
| [155581364614](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364614) | 2026-12-19T01:59:27Z | 11 | failure |
| [155620522084](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155620522084) | 2026-12-19T03:44:21Z | 13 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155369074156](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074156) | 2026-12-18T19:19:51Z | 11 | success |
| [155369074434](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074434) | 2026-12-18T19:29:25Z | 10 | success |
| [155581364363](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364363) | 2026-12-19T01:19:39Z | 11 | success |
| [155581364596](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364596) | 2026-12-19T01:39:32Z | 10 | success |
| [155620522068](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155620522068) | 2026-12-19T03:44:22Z | 10 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155302458029](https://github.com/ROCm/TheRock/actions/runs/50292282163/job/155302458029) | 2026-12-18T17:31:07Z | 13 | failure |
| [155344983552](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983552) | 2026-12-18T18:32:19Z | 16 | success |
| [155344984252](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984252) | 2026-12-18T20:36:34Z | 12 | failure |
| [155581364366](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364366) | 2026-12-19T01:21:27Z | 12 | success |
| [155581364720](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364720) | 2026-12-19T01:55:51Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155344983806](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983806) | 2026-12-18T18:08:55Z | 20 | success |
| [155344984098](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344984098) | 2026-12-18T18:44:36Z | 20 | failure |
| [155369073451](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369073451) | 2026-12-18T19:19:57Z | 20 | failure |
| [155369074871](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074871) | 2026-12-18T19:25:40Z | 20 | success |
| [155620521633](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155620521633) | 2026-12-19T03:45:26Z | 20 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155186259303](https://github.com/ROCm/TheRock/actions/runs/50292282163/job/155186259303) | 2026-12-18T14:58:43Z | 17 | success |
| [155344983649](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155344983649) | 2026-12-18T18:36:57Z | 17 | failure |
| [155368127830](https://github.com/ROCm/TheRock/actions/runs/50292282163/job/155368127830) | 2026-12-18T19:12:48Z | 17 | failure |
| [155369074765](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155369074765) | 2026-12-18T19:47:34Z | 17 | failure |
| [155581364362](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364362) | 2026-12-19T01:51:20Z | 17 | failure |

</details>

[Run 85](https://github.com/auppari81/slow-machine-detector/actions/runs/50450681715) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
