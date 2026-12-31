# Slow test machine status

Generated 2026-12-31T12:58:48Z

**13 flagged** · 7 clear · 8 stale · 0 with insufficient data

**818 distinct checks in 48 h.** Latest completion 2026-12-31T12:46:44Z. This poll removed 0 repeated job IDs and 50 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 35 | 5 | 0 | 2026-12-31T11:58:47Z |
| wshctr-halobox-b48-05 | Flagged | open | 24 | 11 | 1 | 2026-12-31T12:46:32Z |
| wshsh1 | Flagged | open | 57 | 6 | 0 | 2026-12-31T11:09:36Z |
| wshsh11 | Flagged | open | 23 | 22 | 3 | 2026-12-31T05:52:00Z |
| wshsh14 | Flagged | open | 26 | 13 | 3 | 2026-12-31T12:21:50Z |
| wshsh15 | Flagged | open | 32 | 8 | 2 | 2026-12-31T12:46:30Z |
| wshsh16 | Flagged | open | 26 | 13 | 3 | 2026-12-31T12:21:44Z |
| wshsh2 | Flagged | open | 21 | 11 | 3 | 2026-12-31T12:25:42Z |
| wshsh3 | Flagged | open | 33 | 5 | 2 | 2026-12-31T11:00:42Z |
| wshsh4 | Flagged | open | 27 | 11 | 3 | 2026-12-31T12:21:34Z |
| wshsh5 | Flagged | open | 23 | 13 | 2 | 2026-12-31T12:46:38Z |
| wshsh6 | Flagged | open | 24 | 20 | 1 | 2026-12-31T11:12:08Z |
| wshsh8 | Flagged | open | 21 | 17 | 3 | 2026-12-31T12:46:44Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshctr-halobox-b13-01 | Stale | open | 0 | 5 | 1 | 2026-12-26T10:47:09Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 58 | 0 | 0 | 2026-12-31T10:47:46Z |
| CS-ROC-DT043 | Clear | — | 67 | 1 | 1 | 2026-12-31T11:18:58Z |
| CS-RORDMZ-DT218 | Clear | — | 66 | 0 | 0 | 2026-12-31T10:23:00Z |
| CS-RORDMZ-DT238 | Clear | — | 64 | 0 | 0 | 2026-12-31T11:54:15Z |
| CS-RORDMZ-DT240 | Clear | — | 66 | 0 | 0 | 2026-12-31T11:12:03Z |
| CS-RORDMZ-DT242 | Clear | — | 56 | 1 | 0 | 2026-12-31T10:58:32Z |
| CS-RORDMZ-DT244 | Clear | — | 69 | 1 | 0 | 2026-12-31T11:24:04Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163434435431](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435431) | 2026-12-30T17:54:28Z | 5 | success |
| [163543054052](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054052) | 2026-12-30T21:13:04Z | 5 | success |
| [163879119857](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879119857) | 2026-12-31T11:02:37Z | 5 | success |
| [163879120070](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879120070) | 2026-12-31T11:06:54Z | 4 | success |
| [163967017761](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967017761) | 2026-12-31T11:58:47Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163733583946](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163733583946) | 2026-12-31T03:20:16Z | 11 | success |
| [163809422507](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163809422507) | 2026-12-31T06:10:27Z | 11 | cancelled |
| [163879120238](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879120238) | 2026-12-31T10:52:28Z | 12 | success |
| [163879120370](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879120370) | 2026-12-31T11:38:45Z | 12 | failure |
| [163967018045](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967018045) | 2026-12-31T12:46:32Z | 11 | cancelled |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163543054805](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054805) | 2026-12-30T20:39:58Z | 6 | success |
| [163543055811](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543055811) | 2026-12-30T21:05:43Z | 6 | success |
| [163879118686](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118686) | 2026-12-31T10:16:20Z | 6 | success |
| [163879118812](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118812) | 2026-12-31T10:24:28Z | 7 | success |
| [163879120073](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879120073) | 2026-12-31T11:09:36Z | 6 | success |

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
| [163543054083](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054083) | 2026-12-30T22:20:06Z | 13 | failure |
| [163733819872](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163733819872) | 2026-12-31T04:10:34Z | 13 | failure |
| [163879119516](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879119516) | 2026-12-31T10:37:03Z | 13 | success |
| [163879120182](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879120182) | 2026-12-31T11:46:06Z | 13 | cancelled |
| [163967015873](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967015873) | 2026-12-31T12:21:50Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163543054316](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054316) | 2026-12-30T20:31:05Z | 8 | success |
| [163543055361](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543055361) | 2026-12-30T20:43:35Z | 8 | success |
| [163543055932](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543055932) | 2026-12-30T21:16:55Z | 7 | failure |
| [163879118768](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118768) | 2026-12-31T10:39:33Z | 8 | failure |
| [163967017135](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967017135) | 2026-12-31T12:46:30Z | 7 | cancelled |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163543054680](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054680) | 2026-12-30T20:53:40Z | 13 | failure |
| [163733585183](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163733585183) | 2026-12-31T03:56:28Z | 13 | cancelled |
| [163800017457](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163800017457) | 2026-12-31T05:49:27Z | 16 | cancelled |
| [163879120388](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879120388) | 2026-12-31T11:38:58Z | 13 | failure |
| [163967016777](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967016777) | 2026-12-31T12:21:44Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163543054645](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054645) | 2026-12-30T20:54:05Z | 11 | failure |
| [163800017627](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163800017627) | 2026-12-31T05:49:22Z | 11 | cancelled |
| [163879119050](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879119050) | 2026-12-31T10:22:32Z | 11 | success |
| [163879118786](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118786) | 2026-12-31T11:25:43Z | 11 | failure |
| [163967018535](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967018535) | 2026-12-31T12:25:42Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163434435312](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435312) | 2026-12-30T18:30:43Z | 3 | failure |
| [163543054585](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054585) | 2026-12-30T20:26:06Z | 7 | success |
| [163733584151](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163733584151) | 2026-12-31T03:38:59Z | 6 | failure |
| [163879119533](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879119533) | 2026-12-31T10:48:23Z | 5 | success |
| [163879119919](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879119919) | 2026-12-31T11:00:42Z | 5 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163543054435](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054435) | 2026-12-30T20:49:43Z | 11 | failure |
| [163733584854](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163733584854) | 2026-12-31T03:56:17Z | 11 | cancelled |
| [163764337591](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163764337591) | 2026-12-31T04:31:07Z | 11 | failure |
| [163879120068](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879120068) | 2026-12-31T11:14:37Z | 11 | success |
| [163967018371](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967018371) | 2026-12-31T12:21:34Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163434434525](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434525) | 2026-12-30T19:16:43Z | 13 | failure |
| [163543054406](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054406) | 2026-12-30T20:31:06Z | 13 | success |
| [163543055386](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543055386) | 2026-12-30T21:09:27Z | 12 | failure |
| [163879118824](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118824) | 2026-12-31T11:46:11Z | 13 | cancelled |
| [163967015898](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967015898) | 2026-12-31T12:46:38Z | 13 | cancelled |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163733820356](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163733820356) | 2026-12-31T05:25:25Z | 20 | cancelled |
| [163800017551](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163800017551) | 2026-12-31T05:49:44Z | 20 | cancelled |
| [163817952328](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163817952328) | 2026-12-31T06:19:20Z | 20 | cancelled |
| [163879118744](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118744) | 2026-12-31T10:07:51Z | 20 | success |
| [163879118982](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118982) | 2026-12-31T11:12:08Z | 19 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163543054101](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543054101) | 2026-12-30T22:50:43Z | 17 | failure |
| [163784447999](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163784447999) | 2026-12-31T05:21:53Z | 18 | failure |
| [163879118374](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118374) | 2026-12-31T10:18:23Z | 18 | failure |
| [163879118817](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118817) | 2026-12-31T11:46:19Z | 17 | cancelled |
| [163967017978](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967017978) | 2026-12-31T12:46:44Z | 17 | cancelled |

</details>

[Run 275](https://github.com/auppari81/slow-machine-detector/actions/runs/52968143375) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
