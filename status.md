# Slow test machine status

Generated 2026-12-22T22:47:06Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**752 distinct checks in 48 h.** Latest completion 2026-12-22T22:28:08Z. This poll removed 0 repeated job IDs and 163 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 31 | 4 | 1 | 2026-12-22T21:17:12Z |
| wshctr-halobox-b13-01 | Flagged | open | 30 | 5 | 1 | 2026-12-22T18:51:44Z |
| wshctr-halobox-b48-05 | Flagged | open | 22 | 11 | 3 | 2026-12-22T22:28:08Z |
| wshsh11 | Flagged | open | 21 | 22 | 2 | 2026-12-22T21:43:02Z |
| wshsh14 | Flagged | open | 22 | 13 | 3 | 2026-12-22T17:30:56Z |
| wshsh15 | Flagged | open | 24 | 8 | 2 | 2026-12-22T19:23:56Z |
| wshsh16 | Flagged | open | 25 | 12 | 2 | 2026-12-22T17:50:35Z |
| wshsh2 | Flagged | open | 21 | 11 | 2 | 2026-12-22T17:54:35Z |
| wshsh3 | Flagged | open | 23 | 11 | 1 | 2026-12-22T16:51:03Z |
| wshsh4 | Flagged | open | 26 | 11 | 4 | 2026-12-22T18:14:57Z |
| wshsh5 | Flagged | open | 29 | 12 | 4 | 2026-12-22T21:31:28Z |
| wshsh6 | Flagged | open | 21 | 20 | 4 | 2026-12-22T20:54:56Z |
| wshsh8 | Flagged | open | 19 | 17 | 2 | 2026-12-22T17:59:40Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 59 | 0 | 0 | 2026-12-22T19:05:53Z |
| CS-ROC-DT043 | Clear | — | 61 | 1 | 0 | 2026-12-22T19:01:09Z |
| CS-RORDMZ-DT218 | Clear | — | 52 | 1 | 0 | 2026-12-22T19:13:23Z |
| CS-RORDMZ-DT238 | Clear | — | 69 | 0 | 0 | 2026-12-22T18:57:10Z |
| CS-RORDMZ-DT240 | Clear | — | 64 | 1 | 0 | 2026-12-22T21:58:05Z |
| CS-RORDMZ-DT242 | Clear | — | 65 | 0 | 0 | 2026-12-22T18:52:14Z |
| CS-RORDMZ-DT244 | Clear | — | 68 | 0 | 0 | 2026-12-22T18:59:23Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157846762627](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762627) | 2026-12-22T17:08:09Z | 3 | success |
| [157846762053](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762053) | 2026-12-22T17:20:03Z | 4 | success |
| [157846763482](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846763482) | 2026-12-22T17:57:34Z | 3 | success |
| [157935875160](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157935875160) | 2026-12-22T19:23:35Z | 4 | failure |
| [158029562104](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/158029562104) | 2026-12-22T21:17:12Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157794518588](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794518588) | 2026-12-22T16:28:10Z | 6 | success |
| [157846762796](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762796) | 2026-12-22T17:03:22Z | 5 | success |
| [157846762804](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762804) | 2026-12-22T17:09:42Z | 5 | success |
| [157846762844](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762844) | 2026-12-22T17:19:37Z | 6 | success |
| [157846763385](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846763385) | 2026-12-22T18:51:44Z | 5 | failure |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157653864996](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157653864996) | 2026-12-22T13:15:16Z | 11 | failure |
| [157794513824](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794513824) | 2026-12-22T16:19:39Z | 11 | success |
| [157846762069](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762069) | 2026-12-22T17:15:09Z | 11 | success |
| [157846763165](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846763165) | 2026-12-22T18:17:42Z | 11 | failure |
| [158063985749](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/158063985749) | 2026-12-22T22:28:08Z | 12 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157628627732](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628627732) | 2026-12-22T12:29:37Z | 21 | success |
| [157628628551](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628628551) | 2026-12-22T13:06:00Z | 21 | failure |
| [157794514265](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794514265) | 2026-12-22T15:57:06Z | 22 | success |
| [157794517147](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794517147) | 2026-12-22T18:02:33Z | 22 | failure |
| [158029562519](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/158029562519) | 2026-12-22T21:43:02Z | 22 | cancelled |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157724765531](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157724765531) | 2026-12-22T14:54:46Z | 12 | failure |
| [157794515818](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794515818) | 2026-12-22T16:05:25Z | 13 | success |
| [157794518141](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794518141) | 2026-12-22T16:40:48Z | 12 | failure |
| [157846761978](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846761978) | 2026-12-22T16:57:49Z | 17 | success |
| [157846762601](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762601) | 2026-12-22T17:30:56Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157794514850](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794514850) | 2026-12-22T16:02:37Z | 8 | success |
| [157794517396](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794517396) | 2026-12-22T16:36:22Z | 8 | failure |
| [157846762538](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762538) | 2026-12-22T16:57:32Z | 8 | success |
| [157846762777](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762777) | 2026-12-22T17:25:22Z | 8 | success |
| [157935870969](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157935870969) | 2026-12-22T19:23:56Z | 7 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157794514701](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794514701) | 2026-12-22T15:53:43Z | 13 | success |
| [157794516396](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794516396) | 2026-12-22T15:58:48Z | 12 | success |
| [157794517218](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794517218) | 2026-12-22T17:03:00Z | 13 | failure |
| [157846762783](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762783) | 2026-12-22T17:16:23Z | 12 | success |
| [157846763246](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846763246) | 2026-12-22T17:50:35Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157794514979](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794514979) | 2026-12-22T16:02:40Z | 11 | success |
| [157794517910](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794517910) | 2026-12-22T16:08:36Z | 11 | success |
| [157794517945](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794517945) | 2026-12-22T16:43:29Z | 11 | failure |
| [157846762551](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762551) | 2026-12-22T17:18:37Z | 12 | success |
| [157846762698](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762698) | 2026-12-22T17:54:35Z | 10 | failure |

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
| [157653865258](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157653865258) | 2026-12-22T13:15:20Z | 11 | failure |
| [157692242248](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157692242248) | 2026-12-22T14:10:29Z | 11 | failure |
| [157794514606](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794514606) | 2026-12-22T16:06:22Z | 11 | success |
| [157794518700](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794518700) | 2026-12-22T16:10:47Z | 11 | failure |
| [157794518903](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794518903) | 2026-12-22T18:14:57Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157794518293](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794518293) | 2026-12-22T16:40:06Z | 12 | failure |
| [157846762109](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762109) | 2026-12-22T16:57:01Z | 12 | success |
| [157846762469](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762469) | 2026-12-22T17:30:26Z | 12 | failure |
| [157935867895](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157935867895) | 2026-12-22T19:24:14Z | 13 | failure |
| [158029561518](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/158029561518) | 2026-12-22T21:31:28Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157544221343](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157544221343) | 2026-12-22T10:48:53Z | 20 | failure |
| [157794515390](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794515390) | 2026-12-22T16:24:12Z | 21 | failure |
| [157846762081](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762081) | 2026-12-22T16:58:59Z | 20 | success |
| [157846762387](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762387) | 2026-12-22T17:33:23Z | 20 | failure |
| [157935866728](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157935866728) | 2026-12-22T20:54:56Z | 20 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157544221917](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157544221917) | 2026-12-22T10:13:29Z | 17 | success |
| [157544221609](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157544221609) | 2026-12-22T10:47:27Z | 17 | failure |
| [157628626696](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628626696) | 2026-12-22T12:38:04Z | 17 | success |
| [157794515092](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794515092) | 2026-12-22T15:54:07Z | 18 | success |
| [157794517090](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794517090) | 2026-12-22T17:59:40Z | 17 | failure |

</details>

[Run 143](https://github.com/auppari81/slow-machine-detector/actions/runs/51186959322) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
