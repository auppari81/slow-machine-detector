# Slow test machine status

Generated 2026-12-23T01:08:27Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**870 distinct checks in 48 h.** Latest completion 2026-12-22T23:51:05Z. This poll removed 128 repeated job IDs and 326 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 35 | 3 | 0 | 2026-12-22T22:18:41Z |
| wshctr-halobox-b13-01 | Flagged | open | 39 | 5 | 1 | 2026-12-22T22:23:52Z |
| wshctr-halobox-b48-05 | Flagged | open | 23 | 11 | 3 | 2026-12-22T22:28:08Z |
| wshsh11 | Flagged | open | 26 | 22 | 0 | 2026-12-22T22:30:17Z |
| wshsh14 | Flagged | open | 26 | 12 | 2 | 2026-12-22T23:44:59Z |
| wshsh15 | Flagged | open | 26 | 8 | 2 | 2026-12-22T23:03:25Z |
| wshsh16 | Flagged | open | 29 | 12 | 3 | 2026-12-22T23:43:35Z |
| wshsh2 | Flagged | open | 24 | 11 | 2 | 2026-12-22T22:32:41Z |
| wshsh3 | Flagged | open | 23 | 11 | 1 | 2026-12-22T16:51:03Z |
| wshsh4 | Flagged | open | 30 | 11 | 3 | 2026-12-22T23:13:59Z |
| wshsh5 | Flagged | open | 31 | 12 | 4 | 2026-12-22T22:50:57Z |
| wshsh6 | Flagged | open | 23 | 20 | 3 | 2026-12-22T22:36:18Z |
| wshsh8 | Flagged | open | 23 | 17 | 2 | 2026-12-22T23:51:05Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 68 | 0 | 0 | 2026-12-22T22:31:22Z |
| CS-ROC-DT043 | Clear | — | 71 | 0 | 0 | 2026-12-22T22:27:00Z |
| CS-RORDMZ-DT218 | Clear | — | 62 | 0 | 0 | 2026-12-22T22:48:55Z |
| CS-RORDMZ-DT238 | Clear | — | 78 | 1 | 0 | 2026-12-22T22:35:50Z |
| CS-RORDMZ-DT240 | Clear | — | 79 | 1 | 0 | 2026-12-22T22:25:06Z |
| CS-RORDMZ-DT242 | Clear | — | 76 | 1 | 0 | 2026-12-22T22:25:52Z |
| CS-RORDMZ-DT244 | Clear | — | 78 | 0 | 0 | 2026-12-22T22:24:41Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158026630871](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026630871) | 2026-12-22T20:56:12Z | 4 | success |
| [158026631263](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026631263) | 2026-12-22T21:06:53Z | 3 | success |
| [158029562104](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/158029562104) | 2026-12-22T21:17:12Z | 4 | success |
| [158026631565](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026631565) | 2026-12-22T21:41:07Z | 3 | success |
| [158061276000](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061276000) | 2026-12-22T22:18:41Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158054739839](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/158054739839) | 2026-12-22T21:41:50Z | 6 | success |
| [158061277152](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061277152) | 2026-12-22T21:50:24Z | 5 | success |
| [158061276860](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061276860) | 2026-12-22T22:02:53Z | 5 | success |
| [158061277393](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061277393) | 2026-12-22T22:14:41Z | 5 | success |
| [158061277235](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061277235) | 2026-12-22T22:23:52Z | 5 | failure |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157794513824](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794513824) | 2026-12-22T16:19:39Z | 11 | success |
| [157846762069](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762069) | 2026-12-22T17:15:09Z | 11 | success |
| [157846763165](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846763165) | 2026-12-22T18:17:42Z | 11 | failure |
| [158026630819](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026630819) | 2026-12-22T21:54:34Z | 11 | failure |
| [158063985749](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/158063985749) | 2026-12-22T22:28:08Z | 12 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158026631061](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026631061) | 2026-12-22T21:11:13Z | 22 | success |
| [158029562519](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/158029562519) | 2026-12-22T21:43:02Z | 22 | cancelled |
| [158061276908](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061276908) | 2026-12-22T22:00:49Z | 22 | success |
| [158061277132](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061277132) | 2026-12-22T22:19:53Z | 21 | success |
| [158061276509](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061276509) | 2026-12-22T22:30:17Z | 22 | success |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157846762601](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762601) | 2026-12-22T17:30:56Z | 13 | failure |
| [158026630023](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026630023) | 2026-12-22T21:02:27Z | 12 | success |
| [158026631038](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026631038) | 2026-12-22T21:10:30Z | 12 | success |
| [158026630506](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026630506) | 2026-12-22T21:37:45Z | 12 | success |
| [158061275565](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061275565) | 2026-12-22T23:44:59Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157846762538](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762538) | 2026-12-22T16:57:32Z | 8 | success |
| [157846762777](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762777) | 2026-12-22T17:25:22Z | 8 | success |
| [157935870969](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157935870969) | 2026-12-22T19:23:56Z | 7 | failure |
| [158026630100](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026630100) | 2026-12-22T21:00:24Z | 8 | success |
| [158026630676](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026630676) | 2026-12-22T23:03:25Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157846763246](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846763246) | 2026-12-22T17:50:35Z | 12 | failure |
| [158026630490](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026630490) | 2026-12-22T20:55:12Z | 12 | success |
| [158026630886](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026630886) | 2026-12-22T21:03:59Z | 13 | success |
| [158026631164](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026631164) | 2026-12-22T21:37:15Z | 12 | failure |
| [158061275607](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061275607) | 2026-12-22T23:43:35Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157846762551](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762551) | 2026-12-22T17:18:37Z | 12 | success |
| [157846762698](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762698) | 2026-12-22T17:54:35Z | 10 | failure |
| [158026630498](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026630498) | 2026-12-22T20:56:17Z | 11 | success |
| [158026631153](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026631153) | 2026-12-22T21:29:13Z | 11 | failure |
| [158061276612](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061276612) | 2026-12-22T22:32:41Z | 10 | success |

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
| [157794518903](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794518903) | 2026-12-22T18:14:57Z | 11 | failure |
| [158024753490](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158024753490) | 2026-12-22T20:52:30Z | 15 | success |
| [158026630546](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026630546) | 2026-12-22T21:23:01Z | 11 | success |
| [158054739948](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/158054739948) | 2026-12-22T22:09:56Z | 11 | failure |
| [158061277351](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061277351) | 2026-12-22T23:13:59Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157846762469](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762469) | 2026-12-22T17:30:26Z | 12 | failure |
| [157935867895](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157935867895) | 2026-12-22T19:24:14Z | 13 | failure |
| [158026630698](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026630698) | 2026-12-22T20:56:37Z | 12 | success |
| [158029561518](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/158029561518) | 2026-12-22T21:31:28Z | 12 | failure |
| [158061275989](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061275989) | 2026-12-22T22:50:57Z | 13 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157846762081](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762081) | 2026-12-22T16:58:59Z | 20 | success |
| [157846762387](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762387) | 2026-12-22T17:33:23Z | 20 | failure |
| [157935866728](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157935866728) | 2026-12-22T20:54:56Z | 20 | failure |
| [158026630836](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026630836) | 2026-12-22T21:28:53Z | 20 | success |
| [158054742402](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/158054742402) | 2026-12-22T22:36:18Z | 20 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157794517090](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794517090) | 2026-12-22T17:59:40Z | 17 | failure |
| [158026630416](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026630416) | 2026-12-22T21:17:00Z | 17 | success |
| [158026631516](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158026631516) | 2026-12-22T21:33:16Z | 17 | success |
| [158061275642](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061275642) | 2026-12-22T21:45:42Z | 17 | success |
| [158061276058](https://github.com/ROCm/TheRock/actions/runs/51104502992/job/158061276058) | 2026-12-22T23:51:05Z | 16 | failure |

</details>

[Run 144](https://github.com/auppari81/slow-machine-detector/actions/runs/51208890324) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
