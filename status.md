# Slow test machine status

Generated 2026-12-29T18:51:08Z

**13 flagged** · 7 clear · 8 stale · 0 with insufficient data

**587 distinct checks in 48 h.** Latest completion 2026-12-29T17:16:58Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 25 | 4 | 0 | 2026-12-29T15:23:19Z |
| wshctr-halobox-b48-05 | Flagged | open | 14 | 12 | 3 | 2026-12-29T10:12:00Z |
| wshsh1 | Flagged | open | 51 | 6 | 0 | 2026-12-29T15:33:41Z |
| wshsh11 | Flagged | open | 15 | 22 | 2 | 2026-12-29T15:38:39Z |
| wshsh14 | Flagged | open | 21 | 13 | 1 | 2026-12-29T15:25:50Z |
| wshsh15 | Flagged | open | 15 | 8 | 2 | 2026-12-29T15:49:31Z |
| wshsh16 | Flagged | open | 14 | 13 | 3 | 2026-12-29T15:37:42Z |
| wshsh2 | Flagged | open | 19 | 11 | 3 | 2026-12-29T16:06:12Z |
| wshsh3 | Flagged | open | 27 | 3 | 0 | 2026-12-29T15:37:15Z |
| wshsh4 | Flagged | open | 17 | 11 | 2 | 2026-12-29T15:27:46Z |
| wshsh5 | Flagged | open | 18 | 13 | 0 | 2026-12-29T12:38:41Z |
| wshsh6 | Flagged | open | 14 | 20 | 4 | 2026-12-29T12:43:19Z |
| wshsh8 | Flagged | open | 12 | 18 | 1 | 2026-12-29T17:16:58Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshctr-halobox-b13-01 | Stale | open | 0 | 5 | 1 | 2026-12-26T10:47:09Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 50 | 1 | 0 | 2026-12-29T15:17:18Z |
| CS-ROC-DT043 | Clear | — | 45 | 1 | 0 | 2026-12-29T15:34:04Z |
| CS-RORDMZ-DT218 | Clear | — | 49 | 1 | 0 | 2026-12-29T15:24:48Z |
| CS-RORDMZ-DT238 | Clear | — | 43 | 0 | 0 | 2026-12-29T15:31:12Z |
| CS-RORDMZ-DT240 | Clear | — | 48 | 0 | 0 | 2026-12-29T15:24:31Z |
| CS-RORDMZ-DT242 | Clear | — | 47 | 1 | 0 | 2026-12-29T15:26:34Z |
| CS-RORDMZ-DT244 | Clear | — | 43 | 1 | 0 | 2026-12-29T15:28:06Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162355247382](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247382) | 2026-12-29T09:53:03Z | 5 | success |
| [162458234154](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458234154) | 2026-12-29T12:48:19Z | 5 | success |
| [162546054386](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054386) | 2026-12-29T14:55:43Z | 4 | success |
| [162546054902](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054902) | 2026-12-29T15:11:55Z | 4 | success |
| [162546055030](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546055030) | 2026-12-29T15:23:19Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162132977735](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162132977735) | 2026-12-29T01:19:45Z | 11 | cancelled |
| [162220269275](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/162220269275) | 2026-12-29T03:55:41Z | 12 | failure |
| [162294658110](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658110) | 2026-12-29T07:15:21Z | 11 | failure |
| [162332968307](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332968307) | 2026-12-29T08:39:31Z | 12 | failure |
| [162355247249](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247249) | 2026-12-29T10:12:00Z | 12 | cancelled |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162546054283](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054283) | 2026-12-29T14:50:54Z | 6 | success |
| [162546054514](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054514) | 2026-12-29T14:57:59Z | 6 | success |
| [162546054547](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054547) | 2026-12-29T15:08:33Z | 5 | success |
| [162546054768](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054768) | 2026-12-29T15:15:49Z | 6 | success |
| [162546055279](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546055279) | 2026-12-29T15:33:41Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162332970195](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332970195) | 2026-12-29T08:37:15Z | 22 | failure |
| [162355246464](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355246464) | 2026-12-29T08:42:17Z | 22 | success |
| [162355247528](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247528) | 2026-12-29T09:27:18Z | 22 | success |
| [162355247637](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247637) | 2026-12-29T09:32:58Z | 22 | success |
| [162546054611](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054611) | 2026-12-29T15:38:39Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162458234151](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458234151) | 2026-12-29T14:34:04Z | 13 | failure |
| [162546054301](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054301) | 2026-12-29T14:51:27Z | 12 | success |
| [162546054507](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054507) | 2026-12-29T15:04:51Z | 13 | success |
| [162546054726](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054726) | 2026-12-29T15:22:11Z | 12 | success |
| [162546054789](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054789) | 2026-12-29T15:25:50Z | 13 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162449986535](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162449986535) | 2026-12-29T13:10:05Z | 8 | success |
| [162546053991](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546053991) | 2026-12-29T14:13:02Z | 8 | success |
| [162546054160](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054160) | 2026-12-29T15:12:38Z | 8 | failure |
| [162546055130](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546055130) | 2026-12-29T15:16:22Z | 7 | success |
| [162546055278](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546055278) | 2026-12-29T15:49:31Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162331517350](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162331517350) | 2026-12-29T07:36:41Z | 13 | success |
| [162332968159](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332968159) | 2026-12-29T08:39:48Z | 13 | failure |
| [162355246752](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355246752) | 2026-12-29T09:13:51Z | 13 | failure |
| [162355247435](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247435) | 2026-12-29T09:51:38Z | 13 | failure |
| [162546055092](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546055092) | 2026-12-29T15:37:42Z | 13 | success |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162355246124](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355246124) | 2026-12-29T09:37:34Z | 11 | failure |
| [162458231965](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458231965) | 2026-12-29T11:45:19Z | 11 | success |
| [162458232402](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458232402) | 2026-12-29T12:01:31Z | 11 | success |
| [162458233111](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458233111) | 2026-12-29T13:05:34Z | 11 | failure |
| [162546054518](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054518) | 2026-12-29T16:06:12Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162475891082](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162475891082) | 2026-12-29T13:15:11Z | 3 | cancelled |
| [162546053971](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546053971) | 2026-12-29T14:54:10Z | 4 | success |
| [162546054567](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054567) | 2026-12-29T15:05:24Z | 3 | success |
| [162546054500](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054500) | 2026-12-29T15:17:57Z | 7 | success |
| [162546055242](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546055242) | 2026-12-29T15:37:15Z | 3 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162449982834](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162449982834) | 2026-12-29T12:06:47Z | 11 | failure |
| [162458234045](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458234045) | 2026-12-29T12:11:19Z | 11 | success |
| [162458233910](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458233910) | 2026-12-29T14:15:20Z | 11 | failure |
| [162546054269](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054269) | 2026-12-29T14:51:35Z | 11 | success |
| [162546054633](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054633) | 2026-12-29T15:27:46Z | 11 | success |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162458232017](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458232017) | 2026-12-29T11:52:26Z | 13 | success |
| [162458232478](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458232478) | 2026-12-29T11:57:29Z | 13 | success |
| [162458232604](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458232604) | 2026-12-29T12:02:56Z | 12 | success |
| [162458233473](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458233473) | 2026-12-29T12:14:15Z | 12 | success |
| [162458233837](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458233837) | 2026-12-29T12:38:41Z | 13 | success |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162294658038](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658038) | 2026-12-29T06:47:53Z | 20 | failure |
| [162332968077](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332968077) | 2026-12-29T09:40:42Z | 20 | failure |
| [162385204930](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162385204930) | 2026-12-29T10:46:25Z | 21 | failure |
| [162458232423](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458232423) | 2026-12-29T12:23:14Z | 21 | failure |
| [162458234163](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458234163) | 2026-12-29T12:43:19Z | 20 | success |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162132977328](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162132977328) | 2026-12-29T01:20:07Z | 20 | cancelled |
| [162168223756](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162168223756) | 2026-12-29T02:00:21Z | 18 | cancelled |
| [162332969859](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332969859) | 2026-12-29T08:11:03Z | 18 | success |
| [162332971149](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332971149) | 2026-12-29T08:15:46Z | 17 | success |
| [162546055206](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546055206) | 2026-12-29T17:16:58Z | 17 | failure |

</details>

[Run 248](https://github.com/auppari81/slow-machine-detector/actions/runs/52589635130) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
