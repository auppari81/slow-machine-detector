# Slow test machine status

Generated 2026-12-24T12:51:15Z

**14 flagged** · 7 clear · 7 stale · 0 with insufficient data

**1,061 distinct checks in 48 h.** Latest completion 2026-12-24T12:09:40Z. This poll removed 0 repeated job IDs and 246 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 43 | 4 | 0 | 2026-12-24T08:19:59Z |
| wshctr-halobox-b13-01 | Flagged | open | 66 | 5 | 0 | 2026-12-24T08:27:39Z |
| wshctr-halobox-b48-05 | Flagged | open | 22 | 11 | 3 | 2026-12-24T00:33:17Z |
| wshsh1 | Flagged | open | 36 | 6 | 0 | 2026-12-24T12:09:40Z |
| wshsh11 | Flagged | open | 25 | 22 | 5 | 2026-12-24T03:18:44Z |
| wshsh14 | Flagged | open | 31 | 12 | 2 | 2026-12-24T04:55:01Z |
| wshsh15 | Flagged | open | 28 | 8 | 1 | 2026-12-24T11:04:47Z |
| wshsh16 | Flagged | open | 33 | 13 | 0 | 2026-12-24T11:46:10Z |
| wshsh2 | Flagged | open | 23 | 11 | 2 | 2026-12-24T09:13:39Z |
| wshsh3 | Flagged | open | 17 | 6 | 2 | 2026-12-24T08:27:50Z |
| wshsh4 | Flagged | open | 31 | 11 | 1 | 2026-12-24T10:03:48Z |
| wshsh5 | Flagged | open | 31 | 12 | 4 | 2026-12-24T04:34:51Z |
| wshsh6 | Flagged | open | 34 | 21 | 2 | 2026-12-24T11:05:07Z |
| wshsh8 | Flagged | open | 22 | 17 | 3 | 2026-12-24T11:20:09Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 79 | 0 | 0 | 2026-12-24T11:19:02Z |
| CS-ROC-DT043 | Clear | — | 79 | 1 | 1 | 2026-12-24T08:32:06Z |
| CS-RORDMZ-DT218 | Clear | — | 87 | 0 | 0 | 2026-12-24T08:29:05Z |
| CS-RORDMZ-DT238 | Clear | — | 86 | 1 | 0 | 2026-12-24T08:13:25Z |
| CS-RORDMZ-DT240 | Clear | — | 99 | 0 | 0 | 2026-12-24T08:27:45Z |
| CS-RORDMZ-DT242 | Clear | — | 104 | 1 | 0 | 2026-12-24T10:28:16Z |
| CS-RORDMZ-DT244 | Clear | — | 85 | 0 | 0 | 2026-12-24T10:26:25Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158996586677](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996586677) | 2026-12-23T22:30:18Z | 5 | success |
| [158996587454](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996587454) | 2026-12-23T23:21:20Z | 4 | success |
| [159130693063](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/159130693063) | 2026-12-24T02:43:03Z | 4 | success |
| [159271217312](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159271217312) | 2026-12-24T07:38:18Z | 3 | success |
| [159278885772](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885772) | 2026-12-24T08:19:59Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159130694654](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/159130694654) | 2026-12-24T02:39:08Z | 5 | success |
| [159178777983](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/159178777983) | 2026-12-24T04:22:48Z | 5 | success |
| [159278885175](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885175) | 2026-12-24T07:57:23Z | 5 | success |
| [159278885786](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885786) | 2026-12-24T08:07:53Z | 5 | success |
| [159278886251](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886251) | 2026-12-24T08:27:39Z | 5 | success |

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
| [159130694276](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/159130694276) | 2026-12-24T02:37:08Z | 6 | success |
| [159278885624](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885624) | 2026-12-24T08:06:42Z | 6 | success |
| [159278886063](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886063) | 2026-12-24T08:12:38Z | 6 | success |
| [159278886463](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886463) | 2026-12-24T08:21:39Z | 5 | success |
| [159415012747](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159415012747) | 2026-12-24T12:09:40Z | 6 | success |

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
| [158997313223](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158997313223) | 2026-12-23T22:56:27Z | 8 | success |
| [158996588215](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996588215) | 2026-12-23T23:10:24Z | 8 | success |
| [158996587180](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996587180) | 2026-12-23T23:14:08Z | 8 | success |
| [159130975880](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/159130975880) | 2026-12-24T04:37:22Z | 8 | failure |
| [159359401594](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159359401594) | 2026-12-24T11:04:47Z | 8 | cancelled |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159278885221](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885221) | 2026-12-24T07:59:02Z | 13 | success |
| [159278885776](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885776) | 2026-12-24T08:11:49Z | 12 | success |
| [159278886169](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886169) | 2026-12-24T10:03:58Z | 13 | cancelled |
| [159400340532](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159400340532) | 2026-12-24T11:27:06Z | 13 | cancelled |
| [159403973893](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159403973893) | 2026-12-24T11:46:10Z | 13 | cancelled |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158944794272](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794272) | 2026-12-23T21:15:48Z | 11 | success |
| [158944793836](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793836) | 2026-12-23T23:18:50Z | 11 | success |
| [159101965180](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/159101965180) | 2026-12-24T02:38:25Z | 11 | cancelled |
| [159198511197](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/159198511197) | 2026-12-24T06:56:41Z | 11 | failure |
| [159278886491](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886491) | 2026-12-24T09:13:39Z | 10 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159101965700](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/159101965700) | 2026-12-24T02:08:39Z | 11 | failure |
| [159130694081](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/159130694081) | 2026-12-24T04:07:25Z | 10 | failure |
| [159278885461](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885461) | 2026-12-24T07:56:39Z | 6 | success |
| [159278885687](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885687) | 2026-12-24T08:08:20Z | 6 | success |
| [159278886397](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886397) | 2026-12-24T08:27:50Z | 5 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158996587405](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996587405) | 2026-12-24T00:30:08Z | 11 | failure |
| [159278885376](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885376) | 2026-12-24T07:59:26Z | 11 | success |
| [159278885983](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885983) | 2026-12-24T08:03:06Z | 11 | success |
| [159278885850](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885850) | 2026-12-24T08:06:42Z | 10 | success |
| [159278886072](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886072) | 2026-12-24T10:03:48Z | 11 | cancelled |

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
| [159101965290](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/159101965290) | 2026-12-24T01:55:28Z | 21 | failure |
| [159134515592](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/159134515592) | 2026-12-24T03:03:10Z | 21 | failure |
| [159179054216](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/159179054216) | 2026-12-24T04:55:18Z | 23 | cancelled |
| [159278885922](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885922) | 2026-12-24T08:35:05Z | 20 | success |
| [159359401369](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159359401369) | 2026-12-24T11:05:07Z | 23 | cancelled |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158944794401](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794401) | 2026-12-23T23:25:55Z | 17 | failure |
| [159156163685](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/159156163685) | 2026-12-24T04:10:42Z | 17 | failure |
| [159179054759](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/159179054759) | 2026-12-24T04:47:18Z | 17 | failure |
| [159278885145](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885145) | 2026-12-24T08:23:25Z | 18 | success |
| [159392430247](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159392430247) | 2026-12-24T11:20:09Z | 17 | cancelled |

</details>

[Run 167](https://github.com/auppari81/slow-machine-detector/actions/runs/51586018331) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
