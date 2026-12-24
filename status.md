# Slow test machine status

Generated 2026-12-24T06:57:14Z

**14 flagged** · 7 clear · 7 stale · 0 with insufficient data

**1,100 distinct checks in 48 h.** Latest completion 2026-12-24T04:55:18Z. This poll removed 236 repeated job IDs and 211 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 44 | 4 | 0 | 2026-12-24T02:43:03Z |
| wshctr-halobox-b13-01 | Flagged | open | 73 | 5 | 0 | 2026-12-24T04:22:48Z |
| wshctr-halobox-b48-05 | Flagged | open | 29 | 11 | 3 | 2026-12-24T00:33:17Z |
| wshsh1 | Flagged | open | 32 | 6 | 0 | 2026-12-24T02:37:08Z |
| wshsh11 | Flagged | open | 27 | 22 | 5 | 2026-12-24T03:18:44Z |
| wshsh14 | Flagged | open | 33 | 12 | 2 | 2026-12-24T04:55:01Z |
| wshsh15 | Flagged | open | 30 | 8 | 2 | 2026-12-23T23:14:08Z |
| wshsh16 | Flagged | open | 31 | 12 | 1 | 2026-12-23T23:17:31Z |
| wshsh2 | Flagged | open | 23 | 11 | 2 | 2026-12-24T02:38:25Z |
| wshsh3 | Flagged | open | 18 | 11 | 4 | 2026-12-24T04:07:25Z |
| wshsh4 | Flagged | open | 31 | 11 | 2 | 2026-12-24T00:30:08Z |
| wshsh5 | Flagged | open | 33 | 12 | 4 | 2026-12-24T04:34:51Z |
| wshsh6 | Flagged | open | 34 | 22 | 2 | 2026-12-24T04:55:18Z |
| wshsh8 | Flagged | open | 23 | 17 | 4 | 2026-12-24T04:47:18Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 82 | 1 | 0 | 2026-12-24T02:48:32Z |
| CS-ROC-DT043 | Clear | — | 83 | 1 | 0 | 2026-12-24T04:26:19Z |
| CS-RORDMZ-DT218 | Clear | — | 88 | 1 | 0 | 2026-12-24T01:49:45Z |
| CS-RORDMZ-DT238 | Clear | — | 88 | 1 | 0 | 2026-12-23T23:15:54Z |
| CS-RORDMZ-DT240 | Clear | — | 100 | 0 | 0 | 2026-12-24T03:31:07Z |
| CS-RORDMZ-DT242 | Clear | — | 106 | 1 | 0 | 2026-12-24T04:17:52Z |
| CS-RORDMZ-DT244 | Clear | — | 92 | 0 | 0 | 2026-12-24T04:19:36Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158944794628](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794628) | 2026-12-23T21:33:07Z | 4 | success |
| [158944794936](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794936) | 2026-12-23T21:49:47Z | 4 | success |
| [158996586677](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996586677) | 2026-12-23T22:30:18Z | 5 | success |
| [158996587454](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996587454) | 2026-12-23T23:21:20Z | 4 | success |
| [159130693063](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/159130693063) | 2026-12-24T02:43:03Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158996587857](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996587857) | 2026-12-23T22:51:56Z | 6 | success |
| [158996588096](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996588096) | 2026-12-23T23:02:05Z | 5 | success |
| [158996588113](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996588113) | 2026-12-23T23:13:44Z | 6 | success |
| [159130694654](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/159130694654) | 2026-12-24T02:39:08Z | 5 | success |
| [159178777983](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/159178777983) | 2026-12-24T04:22:48Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158788624271](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158788624271) | 2026-12-23T19:39:04Z | 11 | failure |
| [158912898697](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912898697) | 2026-12-23T20:26:49Z | 11 | success |
| [158912899102](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912899102) | 2026-12-23T22:29:02Z | 11 | failure |
| [158996587578](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996587578) | 2026-12-23T22:31:05Z | 11 | success |
| [158996588319](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996588319) | 2026-12-24T00:33:17Z | 11 | failure |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158996588376](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996588376) | 2026-12-23T23:00:51Z | 6 | success |
| [158996588462](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996588462) | 2026-12-23T23:07:32Z | 6 | success |
| [158996588746](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996588746) | 2026-12-23T23:16:26Z | 6 | success |
| [159101964911](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/159101964911) | 2026-12-24T01:53:11Z | 6 | success |
| [159130694276](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/159130694276) | 2026-12-24T02:37:08Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158865886453](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158865886453) | 2026-12-23T21:15:58Z | 23 | failure |
| [158944793743](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793743) | 2026-12-23T21:51:16Z | 22 | failure |
| [158996586003](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996586003) | 2026-12-23T22:56:35Z | 22 | failure |
| [158996588320](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996588320) | 2026-12-23T23:16:30Z | 22 | failure |
| [159134516603](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/159134516603) | 2026-12-24T03:18:44Z | 22 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158912899008](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912899008) | 2026-12-23T20:35:52Z | 12 | success |
| [158912899317](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912899317) | 2026-12-23T21:11:02Z | 13 | failure |
| [158944794264](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794264) | 2026-12-23T21:41:25Z | 16 | success |
| [158996585897](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996585897) | 2026-12-23T23:25:30Z | 12 | failure |
| [159179054227](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/159179054227) | 2026-12-24T04:55:01Z | 12 | cancelled |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158865886320](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158865886320) | 2026-12-23T21:09:06Z | 7 | failure |
| [158944793647](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793647) | 2026-12-23T21:20:11Z | 7 | success |
| [158944794481](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794481) | 2026-12-23T22:23:53Z | 8 | failure |
| [158996588215](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996588215) | 2026-12-23T23:10:24Z | 8 | success |
| [158996587180](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996587180) | 2026-12-23T23:14:08Z | 8 | success |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158788624932](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158788624932) | 2026-12-23T17:54:47Z | 12 | success |
| [158865886624](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158865886624) | 2026-12-23T19:18:52Z | 12 | success |
| [158865887102](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158865887102) | 2026-12-23T19:24:36Z | 12 | success |
| [158865886918](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158865886918) | 2026-12-23T21:12:58Z | 12 | success |
| [158944793879](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793879) | 2026-12-23T23:17:31Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158788622670](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158788622670) | 2026-12-23T18:18:34Z | 10 | failure |
| [158865886305](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158865886305) | 2026-12-23T21:08:43Z | 11 | failure |
| [158944794272](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794272) | 2026-12-23T21:15:48Z | 11 | success |
| [158944793836](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793836) | 2026-12-23T23:18:50Z | 11 | success |
| [159101965180](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/159101965180) | 2026-12-24T02:38:25Z | 11 | cancelled |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158944792556](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944792556) | 2026-12-23T21:07:04Z | 11 | success |
| [158944793502](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793502) | 2026-12-23T23:12:52Z | 11 | failure |
| [158996588048](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996588048) | 2026-12-24T01:15:43Z | 11 | failure |
| [159101965700](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/159101965700) | 2026-12-24T02:08:39Z | 11 | failure |
| [159130694081](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/159130694081) | 2026-12-24T04:07:25Z | 10 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158944793989](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793989) | 2026-12-23T21:16:23Z | 11 | success |
| [158944793871](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793871) | 2026-12-23T21:31:30Z | 11 | success |
| [158944794950](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794950) | 2026-12-23T22:07:54Z | 10 | failure |
| [158996585862](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996585862) | 2026-12-23T22:25:23Z | 11 | success |
| [158996587405](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996587405) | 2026-12-24T00:30:08Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158944793719](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793719) | 2026-12-23T21:18:25Z | 12 | success |
| [158944794503](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794503) | 2026-12-23T21:52:27Z | 12 | failure |
| [158996585474](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996585474) | 2026-12-23T22:55:39Z | 13 | failure |
| [158996953615](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158996953615) | 2026-12-23T23:30:47Z | 12 | failure |
| [159130693897](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/159130693897) | 2026-12-24T04:34:51Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158996586821](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996586821) | 2026-12-23T22:29:58Z | 22 | success |
| [158996588143](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996588143) | 2026-12-23T22:37:44Z | 22 | success |
| [159101965290](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/159101965290) | 2026-12-24T01:55:28Z | 21 | failure |
| [159134515592](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/159134515592) | 2026-12-24T03:03:10Z | 21 | failure |
| [159179054216](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/159179054216) | 2026-12-24T04:55:18Z | 23 | cancelled |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158912898692](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912898692) | 2026-12-23T21:17:31Z | 16 | failure |
| [158944793987](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793987) | 2026-12-23T21:21:41Z | 16 | success |
| [158944794401](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794401) | 2026-12-23T23:25:55Z | 17 | failure |
| [159156163685](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/159156163685) | 2026-12-24T04:10:42Z | 17 | failure |
| [159179054759](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/159179054759) | 2026-12-24T04:47:18Z | 17 | failure |

</details>

[Run 163](https://github.com/auppari81/slow-machine-detector/actions/runs/51527668195) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
