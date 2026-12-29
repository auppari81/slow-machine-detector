# Slow test machine status

Generated 2026-12-29T20:51:42Z

**13 flagged** · 7 clear · 8 stale · 0 with insufficient data

**649 distinct checks in 48 h.** Latest completion 2026-12-29T18:42:38Z. This poll removed 0 repeated job IDs and 40 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 28 | 4 | 0 | 2026-12-29T16:57:47Z |
| wshctr-halobox-b48-05 | Flagged | open | 15 | 12 | 3 | 2026-12-29T16:36:54Z |
| wshsh1 | Flagged | open | 56 | 6 | 0 | 2026-12-29T16:45:11Z |
| wshsh11 | Flagged | open | 17 | 21 | 3 | 2026-12-29T17:12:20Z |
| wshsh14 | Flagged | open | 23 | 13 | 0 | 2026-12-29T16:37:09Z |
| wshsh15 | Flagged | open | 18 | 7 | 2 | 2026-12-29T18:42:38Z |
| wshsh16 | Flagged | open | 17 | 13 | 2 | 2026-12-29T17:41:01Z |
| wshsh2 | Flagged | open | 21 | 11 | 3 | 2026-12-29T17:12:03Z |
| wshsh3 | Flagged | open | 28 | 4 | 1 | 2026-12-29T16:27:58Z |
| wshsh4 | Flagged | open | 19 | 11 | 1 | 2026-12-29T16:37:00Z |
| wshsh5 | Flagged | open | 21 | 12 | 1 | 2026-12-29T17:41:13Z |
| wshsh6 | Flagged | open | 18 | 20 | 1 | 2026-12-29T17:12:20Z |
| wshsh8 | Flagged | open | 12 | 18 | 1 | 2026-12-29T17:16:58Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshctr-halobox-b13-01 | Stale | open | 0 | 5 | 1 | 2026-12-26T10:47:09Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 53 | 1 | 0 | 2026-12-29T16:48:17Z |
| CS-ROC-DT043 | Clear | — | 48 | 1 | 0 | 2026-12-29T16:24:44Z |
| CS-RORDMZ-DT218 | Clear | — | 55 | 0 | 0 | 2026-12-29T16:56:21Z |
| CS-RORDMZ-DT238 | Clear | — | 49 | 0 | 0 | 2026-12-29T16:55:33Z |
| CS-RORDMZ-DT240 | Clear | — | 50 | 1 | 0 | 2026-12-29T16:29:46Z |
| CS-RORDMZ-DT242 | Clear | — | 52 | 0 | 0 | 2026-12-29T16:36:49Z |
| CS-RORDMZ-DT244 | Clear | — | 49 | 1 | 0 | 2026-12-29T16:24:48Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162546054902](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054902) | 2026-12-29T15:11:55Z | 4 | success |
| [162546055030](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546055030) | 2026-12-29T15:23:19Z | 4 | success |
| [162616308069](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616308069) | 2026-12-29T16:17:55Z | 4 | success |
| [162616308509](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616308509) | 2026-12-29T16:29:42Z | 4 | success |
| [162644326197](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162644326197) | 2026-12-29T16:57:47Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162220269275](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/162220269275) | 2026-12-29T03:55:41Z | 12 | failure |
| [162294658110](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658110) | 2026-12-29T07:15:21Z | 11 | failure |
| [162332968307](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332968307) | 2026-12-29T08:39:31Z | 12 | failure |
| [162355247249](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247249) | 2026-12-29T10:12:00Z | 12 | cancelled |
| [162616307499](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307499) | 2026-12-29T16:36:54Z | 12 | cancelled |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162616307334](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307334) | 2026-12-29T16:05:54Z | 7 | success |
| [162616307955](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307955) | 2026-12-29T16:13:07Z | 6 | success |
| [162616308475](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616308475) | 2026-12-29T16:21:02Z | 7 | success |
| [162616308793](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616308793) | 2026-12-29T16:30:14Z | 6 | success |
| [162644326445](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162644326445) | 2026-12-29T16:45:11Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162355247528](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247528) | 2026-12-29T09:27:18Z | 22 | success |
| [162355247637](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247637) | 2026-12-29T09:32:58Z | 22 | success |
| [162546054611](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054611) | 2026-12-29T15:38:39Z | 21 | failure |
| [162616307453](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307453) | 2026-12-29T16:29:22Z | 21 | failure |
| [162644326224](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162644326224) | 2026-12-29T17:12:20Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162546054507](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054507) | 2026-12-29T15:04:51Z | 13 | success |
| [162546054726](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054726) | 2026-12-29T15:22:11Z | 12 | success |
| [162546054789](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054789) | 2026-12-29T15:25:50Z | 13 | success |
| [162616307470](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307470) | 2026-12-29T16:08:16Z | 13 | success |
| [162616308236](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616308236) | 2026-12-29T16:37:09Z | 13 | cancelled |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162546055130](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546055130) | 2026-12-29T15:16:22Z | 7 | success |
| [162546055278](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546055278) | 2026-12-29T15:49:31Z | 8 | failure |
| [162616307385](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307385) | 2026-12-29T16:09:11Z | 7 | success |
| [162616308079](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616308079) | 2026-12-29T16:37:03Z | 8 | cancelled |
| [162644328415](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162644328415) | 2026-12-29T18:42:38Z | 7 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162355247435](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247435) | 2026-12-29T09:51:38Z | 13 | failure |
| [162546055092](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546055092) | 2026-12-29T15:37:42Z | 13 | success |
| [162616307336](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307336) | 2026-12-29T16:08:47Z | 13 | success |
| [162616308322](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616308322) | 2026-12-29T16:37:09Z | 12 | cancelled |
| [162644326402](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162644326402) | 2026-12-29T17:41:01Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162458232402](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458232402) | 2026-12-29T12:01:31Z | 11 | success |
| [162458233111](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458233111) | 2026-12-29T13:05:34Z | 11 | failure |
| [162546054518](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054518) | 2026-12-29T16:06:12Z | 11 | failure |
| [162616307953](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307953) | 2026-12-29T16:32:45Z | 11 | success |
| [162644327525](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162644327525) | 2026-12-29T17:12:03Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162546053971](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546053971) | 2026-12-29T14:54:10Z | 4 | success |
| [162546054567](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054567) | 2026-12-29T15:05:24Z | 3 | success |
| [162546054500](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054500) | 2026-12-29T15:17:57Z | 7 | success |
| [162546055242](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546055242) | 2026-12-29T15:37:15Z | 3 | success |
| [162616306810](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616306810) | 2026-12-29T16:27:58Z | 4 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162458233910](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458233910) | 2026-12-29T14:15:20Z | 11 | failure |
| [162546054269](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054269) | 2026-12-29T14:51:35Z | 11 | success |
| [162546054633](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054633) | 2026-12-29T15:27:46Z | 11 | success |
| [162616307346](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307346) | 2026-12-29T16:08:12Z | 11 | success |
| [162616308200](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616308200) | 2026-12-29T16:37:00Z | 11 | cancelled |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162458233473](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458233473) | 2026-12-29T12:14:15Z | 12 | success |
| [162458233837](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458233837) | 2026-12-29T12:38:41Z | 13 | success |
| [162616307476](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307476) | 2026-12-29T16:23:11Z | 12 | success |
| [162616308435](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616308435) | 2026-12-29T16:33:19Z | 12 | success |
| [162644327159](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162644327159) | 2026-12-29T17:41:13Z | 13 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162458234163](https://github.com/ROCm/TheRock/actions/runs/52299659856/job/162458234163) | 2026-12-29T12:43:19Z | 20 | success |
| [162616307834](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307834) | 2026-12-29T16:09:33Z | 19 | success |
| [162616307845](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307845) | 2026-12-29T16:13:20Z | 20 | success |
| [162616307915](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307915) | 2026-12-29T16:37:19Z | 20 | cancelled |
| [162644326289](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162644326289) | 2026-12-29T17:12:20Z | 20 | failure |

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

[Run 249](https://github.com/auppari81/slow-machine-detector/actions/runs/52610886047) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
