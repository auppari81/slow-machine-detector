# Slow test machine status

Generated 2026-12-23T09:38:41Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**891 distinct checks in 48 h.** Latest completion 2026-12-23T06:52:36Z. This poll removed 175 repeated job IDs and 882 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 33 | 3 | 0 | 2026-12-23T03:36:53Z |
| wshctr-halobox-b13-01 | Flagged | open | 48 | 5 | 0 | 2026-12-23T04:52:30Z |
| wshctr-halobox-b48-05 | Flagged | open | 27 | 11 | 3 | 2026-12-23T05:04:40Z |
| wshsh11 | Flagged | open | 24 | 22 | 2 | 2026-12-23T04:47:58Z |
| wshsh14 | Flagged | open | 29 | 13 | 2 | 2026-12-23T06:38:40Z |
| wshsh15 | Flagged | open | 31 | 8 | 1 | 2026-12-23T05:09:24Z |
| wshsh16 | Flagged | open | 31 | 12 | 3 | 2026-12-23T02:57:04Z |
| wshsh2 | Flagged | open | 24 | 11 | 4 | 2026-12-23T05:41:00Z |
| wshsh3 | Flagged | open | 21 | 11 | 1 | 2026-12-22T16:51:03Z |
| wshsh4 | Flagged | open | 27 | 11 | 4 | 2026-12-23T05:44:11Z |
| wshsh5 | Flagged | open | 30 | 13 | 2 | 2026-12-23T05:47:22Z |
| wshsh6 | Flagged | open | 28 | 21 | 1 | 2026-12-23T04:59:56Z |
| wshsh8 | Flagged | open | 24 | 18 | 3 | 2026-12-23T05:43:56Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 67 | 1 | 0 | 2026-12-23T04:50:03Z |
| CS-ROC-DT043 | Clear | — | 70 | 0 | 0 | 2026-12-23T06:52:36Z |
| CS-RORDMZ-DT218 | Clear | — | 66 | 1 | 1 | 2026-12-23T04:46:18Z |
| CS-RORDMZ-DT238 | Clear | — | 69 | 1 | 0 | 2026-12-23T04:45:51Z |
| CS-RORDMZ-DT240 | Clear | — | 84 | 0 | 0 | 2026-12-23T05:26:54Z |
| CS-RORDMZ-DT242 | Clear | — | 75 | 0 | 0 | 2026-12-23T04:46:14Z |
| CS-RORDMZ-DT244 | Clear | — | 83 | 0 | 0 | 2026-12-23T06:29:01Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158026631263](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026631263) | 2026-12-22T21:06:53Z | 3 | success |
| [158029562104](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/158029562104) | 2026-12-22T21:17:12Z | 4 | success |
| [158026631565](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026631565) | 2026-12-22T21:41:07Z | 3 | success |
| [158061276000](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061276000) | 2026-12-22T22:18:41Z | 3 | success |
| [158239237041](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239237041) | 2026-12-23T03:36:53Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158239238599](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239238599) | 2026-12-23T04:14:46Z | 5 | success |
| [158239238823](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239238823) | 2026-12-23T04:25:16Z | 5 | success |
| [158275594948](https://github.com/ROCm/TheRock/actions/runs/51187573240/job/158275594948) | 2026-12-23T04:31:12Z | 6 | success |
| [158285042353](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158285042353) | 2026-12-23T04:40:51Z | 5 | success |
| [158285670939](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/158285670939) | 2026-12-23T04:52:30Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158180962897](https://github.com/ROCm/TheRock/actions/runs/51187573240/job/158180962897) | 2026-12-23T01:29:42Z | 11 | failure |
| [158239237767](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239237767) | 2026-12-23T03:14:28Z | 11 | success |
| [158239237459](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239237459) | 2026-12-23T04:16:38Z | 11 | failure |
| [158239238760](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239238760) | 2026-12-23T04:31:09Z | 11 | success |
| [158285240210](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158285240210) | 2026-12-23T05:04:40Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158061276908](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061276908) | 2026-12-22T22:00:49Z | 22 | success |
| [158061277132](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061277132) | 2026-12-22T22:19:53Z | 21 | success |
| [158061276509](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061276509) | 2026-12-22T22:30:17Z | 22 | success |
| [158180962415](https://github.com/ROCm/TheRock/actions/runs/51187573240/job/158180962415) | 2026-12-23T02:54:17Z | 22 | failure |
| [158239238807](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239238807) | 2026-12-23T04:47:58Z | 22 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158180963227](https://github.com/ROCm/TheRock/actions/runs/51187573240/job/158180963227) | 2026-12-23T01:10:57Z | 13 | success |
| [158239238579](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239238579) | 2026-12-23T04:10:25Z | 12 | success |
| [158239238536](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239238536) | 2026-12-23T04:28:10Z | 12 | success |
| [158275595745](https://github.com/ROCm/TheRock/actions/runs/51187573240/job/158275595745) | 2026-12-23T05:02:19Z | 13 | failure |
| [158346441713](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158346441713) | 2026-12-23T06:38:40Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158180962626](https://github.com/ROCm/TheRock/actions/runs/51187573240/job/158180962626) | 2026-12-23T00:57:38Z | 8 | success |
| [158180963321](https://github.com/ROCm/TheRock/actions/runs/51187573240/job/158180963321) | 2026-12-23T01:01:40Z | 12 | success |
| [158180963229](https://github.com/ROCm/TheRock/actions/runs/51187573240/job/158180963229) | 2026-12-23T01:27:16Z | 8 | success |
| [158239237014](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239237014) | 2026-12-23T03:41:07Z | 8 | failure |
| [158239238297](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239238297) | 2026-12-23T05:09:24Z | 8 | success |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158026630886](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026630886) | 2026-12-22T21:03:59Z | 13 | success |
| [158026631164](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026631164) | 2026-12-22T21:37:15Z | 12 | failure |
| [158061275607](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061275607) | 2026-12-22T23:43:35Z | 13 | failure |
| [158180962414](https://github.com/ROCm/TheRock/actions/runs/51187573240/job/158180962414) | 2026-12-23T02:52:48Z | 12 | failure |
| [158239237200](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239237200) | 2026-12-23T02:57:04Z | 12 | success |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158026631153](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026631153) | 2026-12-22T21:29:13Z | 11 | failure |
| [158061276612](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061276612) | 2026-12-22T22:32:41Z | 10 | success |
| [158180962519](https://github.com/ROCm/TheRock/actions/runs/51187573240/job/158180962519) | 2026-12-23T02:53:08Z | 11 | failure |
| [158239236460](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239236460) | 2026-12-23T03:37:54Z | 11 | failure |
| [158239238201](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239238201) | 2026-12-23T05:41:00Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157628626933](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628626933) | 2026-12-22T12:32:17Z | 15 | success |
| [157653857866](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157653857866) | 2026-12-22T13:34:31Z | 11 | cancelled |
| [157733075583](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157733075583) | 2026-12-22T14:58:36Z | 11 | cancelled |
| [157794514626](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794514626) | 2026-12-22T15:59:10Z | 11 | success |
| [157794517433](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794517433) | 2026-12-22T16:51:03Z | 11 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158026630546](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026630546) | 2026-12-22T21:23:01Z | 11 | success |
| [158054739948](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/158054739948) | 2026-12-22T22:09:56Z | 11 | failure |
| [158061277351](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061277351) | 2026-12-22T23:13:59Z | 11 | failure |
| [158180962408](https://github.com/ROCm/TheRock/actions/runs/51187573240/job/158180962408) | 2026-12-23T01:26:40Z | 11 | failure |
| [158239238016](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239238016) | 2026-12-23T05:44:11Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158180963129](https://github.com/ROCm/TheRock/actions/runs/51187573240/job/158180963129) | 2026-12-23T01:53:10Z | 13 | failure |
| [158239237045](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239237045) | 2026-12-23T02:56:08Z | 13 | success |
| [158239237050](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239237050) | 2026-12-23T03:00:38Z | 13 | success |
| [158239237439](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239237439) | 2026-12-23T04:43:01Z | 13 | success |
| [158285240681](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158285240681) | 2026-12-23T05:47:22Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158180963055](https://github.com/ROCm/TheRock/actions/runs/51187573240/job/158180963055) | 2026-12-23T02:19:24Z | 21 | failure |
| [158239237621](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239237621) | 2026-12-23T03:19:27Z | 21 | success |
| [158239238515](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239238515) | 2026-12-23T04:00:39Z | 20 | success |
| [158239238654](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239238654) | 2026-12-23T04:19:23Z | 21 | success |
| [158239238936](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239238936) | 2026-12-23T04:59:56Z | 21 | success |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158061275642](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061275642) | 2026-12-22T21:45:42Z | 17 | success |
| [158061276058](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061276058) | 2026-12-22T23:51:05Z | 16 | failure |
| [158180962777](https://github.com/ROCm/TheRock/actions/runs/51187573240/job/158180962777) | 2026-12-23T01:23:48Z | 18 | failure |
| [158180963446](https://github.com/ROCm/TheRock/actions/runs/51187573240/job/158180963446) | 2026-12-23T01:56:18Z | 18 | success |
| [158285670043](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/158285670043) | 2026-12-23T05:43:56Z | 18 | failure |

</details>

[Run 149](https://github.com/auppari81/slow-machine-detector/actions/runs/51287359961) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
