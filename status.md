# Slow test machine status

Generated 2026-12-31T07:34:17Z

**13 flagged** · 7 clear · 8 stale · 0 with insufficient data

**932 distinct checks in 48 h.** Latest completion 2026-12-31T06:35:18Z. This poll removed 181 repeated job IDs and 693 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 37 | 5 | 0 | 2026-12-30T21:13:04Z |
| wshctr-halobox-b48-05 | Flagged | open | 23 | 11 | 1 | 2026-12-31T06:10:27Z |
| wshsh1 | Flagged | open | 71 | 6 | 0 | 2026-12-30T21:05:43Z |
| wshsh11 | Flagged | open | 28 | 22 | 3 | 2026-12-31T05:52:00Z |
| wshsh14 | Flagged | open | 30 | 13 | 2 | 2026-12-31T04:10:34Z |
| wshsh15 | Flagged | open | 33 | 8 | 2 | 2026-12-30T21:16:55Z |
| wshsh16 | Flagged | open | 28 | 13 | 2 | 2026-12-31T05:49:27Z |
| wshsh2 | Flagged | open | 26 | 11 | 1 | 2026-12-31T05:49:22Z |
| wshsh3 | Flagged | open | 39 | 3 | 3 | 2026-12-31T03:38:59Z |
| wshsh4 | Flagged | open | 29 | 11 | 3 | 2026-12-31T04:31:07Z |
| wshsh5 | Flagged | open | 27 | 13 | 4 | 2026-12-30T21:09:27Z |
| wshsh6 | Flagged | open | 26 | 20 | 0 | 2026-12-31T06:19:20Z |
| wshsh8 | Flagged | open | 20 | 17 | 3 | 2026-12-31T05:21:53Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshctr-halobox-b13-01 | Stale | open | 0 | 5 | 1 | 2026-12-26T10:47:09Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 71 | 0 | 0 | 2026-12-31T03:39:50Z |
| CS-ROC-DT043 | Clear | — | 77 | 1 | 2 | 2026-12-31T04:02:59Z |
| CS-RORDMZ-DT218 | Clear | — | 77 | 1 | 0 | 2026-12-31T03:49:53Z |
| CS-RORDMZ-DT238 | Clear | — | 71 | 0 | 0 | 2026-12-31T03:40:00Z |
| CS-RORDMZ-DT240 | Clear | — | 76 | 1 | 0 | 2026-12-31T06:07:08Z |
| CS-RORDMZ-DT242 | Clear | — | 68 | 1 | 0 | 2026-12-31T06:35:18Z |
| CS-RORDMZ-DT244 | Clear | — | 75 | 0 | 0 | 2026-12-31T06:08:48Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163389371368](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389371368) | 2026-12-30T16:13:12Z | 5 | success |
| [163389372446](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372446) | 2026-12-30T16:36:28Z | 4 | success |
| [163434434345](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434345) | 2026-12-30T17:24:41Z | 7 | success |
| [163434435431](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435431) | 2026-12-30T17:54:28Z | 5 | success |
| [163543054052](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054052) | 2026-12-30T21:13:04Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163543054404](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054404) | 2026-12-30T20:32:38Z | 11 | success |
| [163543055114](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543055114) | 2026-12-30T20:35:33Z | 12 | success |
| [163543055753](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543055753) | 2026-12-30T21:37:39Z | 11 | failure |
| [163733583946](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163733583946) | 2026-12-31T03:20:16Z | 11 | success |
| [163809422507](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163809422507) | 2026-12-31T06:10:27Z | 11 | cancelled |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163434435888](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435888) | 2026-12-30T17:44:01Z | 6 | success |
| [163543054227](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054227) | 2026-12-30T20:23:45Z | 7 | success |
| [163543054362](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054362) | 2026-12-30T20:30:56Z | 6 | success |
| [163543054805](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054805) | 2026-12-30T20:39:58Z | 6 | success |
| [163543055811](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543055811) | 2026-12-30T21:05:43Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163434434575](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434575) | 2026-12-30T19:17:25Z | 22 | failure |
| [163543054245](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054245) | 2026-12-30T20:43:41Z | 22 | success |
| [163543056081](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543056081) | 2026-12-30T21:47:52Z | 22 | failure |
| [163764337741](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163764337741) | 2026-12-31T04:45:54Z | 21 | cancelled |
| [163784447542](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163784447542) | 2026-12-31T05:52:00Z | 22 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163389372814](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372814) | 2026-12-30T16:39:17Z | 13 | success |
| [163434434382](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434382) | 2026-12-30T17:21:46Z | 14 | success |
| [163434435224](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435224) | 2026-12-30T17:48:06Z | 13 | success |
| [163543054083](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054083) | 2026-12-30T22:20:06Z | 13 | failure |
| [163733819872](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163733819872) | 2026-12-31T04:10:34Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163434436021](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434436021) | 2026-12-30T17:42:04Z | 8 | success |
| [163434436589](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434436589) | 2026-12-30T18:15:47Z | 8 | failure |
| [163543054316](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054316) | 2026-12-30T20:31:05Z | 8 | success |
| [163543055361](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543055361) | 2026-12-30T20:43:35Z | 8 | success |
| [163543055932](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543055932) | 2026-12-30T21:16:55Z | 7 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163434435019](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435019) | 2026-12-30T18:25:05Z | 13 | failure |
| [163543054477](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054477) | 2026-12-30T20:20:28Z | 12 | success |
| [163543054680](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054680) | 2026-12-30T20:53:40Z | 13 | failure |
| [163733585183](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163733585183) | 2026-12-31T03:56:28Z | 13 | cancelled |
| [163800017457](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163800017457) | 2026-12-31T05:49:27Z | 16 | cancelled |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163434433843](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434433843) | 2026-12-30T17:17:17Z | 11 | success |
| [163434435104](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435104) | 2026-12-30T17:47:37Z | 11 | success |
| [163543054488](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054488) | 2026-12-30T20:20:57Z | 11 | success |
| [163543054645](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054645) | 2026-12-30T20:54:05Z | 11 | failure |
| [163800017627](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163800017627) | 2026-12-31T05:49:22Z | 11 | cancelled |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163389372236](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372236) | 2026-12-30T16:18:04Z | 3 | success |
| [163389372648](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372648) | 2026-12-30T17:23:49Z | 3 | failure |
| [163434435312](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435312) | 2026-12-30T18:30:43Z | 3 | failure |
| [163543054585](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054585) | 2026-12-30T20:26:06Z | 7 | success |
| [163733584151](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163733584151) | 2026-12-31T03:38:59Z | 6 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163434435520](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435520) | 2026-12-30T17:24:43Z | 11 | success |
| [163434435494](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435494) | 2026-12-30T18:27:33Z | 11 | failure |
| [163543054435](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054435) | 2026-12-30T20:49:43Z | 11 | failure |
| [163733584854](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163733584854) | 2026-12-31T03:56:17Z | 11 | cancelled |
| [163764337591](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163764337591) | 2026-12-31T04:31:07Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163245011262](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245011262) | 2026-12-30T13:00:33Z | 13 | failure |
| [163389371128](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389371128) | 2026-12-30T17:04:47Z | 12 | failure |
| [163434434525](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434525) | 2026-12-30T19:16:43Z | 13 | failure |
| [163543054406](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054406) | 2026-12-30T20:31:06Z | 13 | success |
| [163543055386](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543055386) | 2026-12-30T21:09:27Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163434436522](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434436522) | 2026-12-30T17:58:50Z | 21 | success |
| [163543053884](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543053884) | 2026-12-30T20:22:55Z | 20 | success |
| [163733820356](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163733820356) | 2026-12-31T05:25:25Z | 20 | cancelled |
| [163800017551](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163800017551) | 2026-12-31T05:49:44Z | 20 | cancelled |
| [163817952328](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163817952328) | 2026-12-31T06:19:20Z | 20 | cancelled |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163434433989](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434433989) | 2026-12-30T17:19:23Z | 17 | success |
| [163434434903](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434903) | 2026-12-30T19:23:05Z | 18 | failure |
| [163543054295](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054295) | 2026-12-30T20:46:44Z | 17 | success |
| [163543054101](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054101) | 2026-12-30T22:50:43Z | 17 | failure |
| [163784447999](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163784447999) | 2026-12-31T05:21:53Z | 18 | failure |

</details>

[Run 271](https://github.com/auppari81/slow-machine-detector/actions/runs/52919063628) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
