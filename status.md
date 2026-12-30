# Slow test machine status

Generated 2026-12-30T14:59:11Z

**13 flagged** · 7 clear · 8 stale · 0 with insufficient data

**925 distinct checks in 48 h.** Latest completion 2026-12-30T13:30:04Z. This poll removed 0 repeated job IDs and 194 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 42 | 5 | 0 | 2026-12-30T08:07:02Z |
| wshctr-halobox-b48-05 | Flagged | open | 24 | 11 | 2 | 2026-12-30T09:23:32Z |
| wshsh1 | Flagged | open | 73 | 7 | 0 | 2026-12-30T08:12:07Z |
| wshsh11 | Flagged | open | 27 | 22 | 4 | 2026-12-30T08:04:39Z |
| wshsh14 | Flagged | open | 29 | 13 | 4 | 2026-12-30T11:14:23Z |
| wshsh15 | Flagged | open | 28 | 8 | 3 | 2026-12-30T08:52:40Z |
| wshsh16 | Flagged | open | 25 | 13 | 1 | 2026-12-30T07:54:47Z |
| wshsh2 | Flagged | open | 26 | 11 | 3 | 2026-12-30T08:07:09Z |
| wshsh3 | Flagged | open | 39 | 4 | 0 | 2026-12-30T13:30:04Z |
| wshsh4 | Flagged | open | 22 | 11 | 3 | 2026-12-30T08:52:17Z |
| wshsh5 | Flagged | open | 32 | 13 | 3 | 2026-12-30T11:44:27Z |
| wshsh6 | Flagged | open | 22 | 20 | 1 | 2026-12-30T07:50:59Z |
| wshsh8 | Flagged | open | 19 | 18 | 2 | 2026-12-30T08:17:04Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshctr-halobox-b13-01 | Stale | open | 0 | 5 | 1 | 2026-12-26T10:47:09Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 73 | 1 | 0 | 2026-12-30T07:50:43Z |
| CS-ROC-DT043 | Clear | — | 71 | 1 | 1 | 2026-12-30T07:54:17Z |
| CS-RORDMZ-DT218 | Clear | — | 79 | 1 | 0 | 2026-12-30T10:45:42Z |
| CS-RORDMZ-DT238 | Clear | — | 71 | 0 | 0 | 2026-12-30T13:05:12Z |
| CS-RORDMZ-DT240 | Clear | — | 78 | 0 | 0 | 2026-12-30T08:27:44Z |
| CS-RORDMZ-DT242 | Clear | — | 67 | 0 | 0 | 2026-12-30T07:53:27Z |
| CS-RORDMZ-DT244 | Clear | — | 78 | 1 | 0 | 2026-12-30T07:59:04Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162982338491](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162982338491) | 2026-12-30T03:15:38Z | 4 | success |
| [163005268261](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163005268261) | 2026-12-30T04:05:43Z | 5 | success |
| [163020570122](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/163020570122) | 2026-12-30T04:46:52Z | 5 | success |
| [163103621327](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621327) | 2026-12-30T07:27:15Z | 5 | success |
| [163103621776](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621776) | 2026-12-30T08:07:02Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162852648941](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162852648941) | 2026-12-29T23:01:41Z | 12 | success |
| [162964366400](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162964366400) | 2026-12-30T02:41:40Z | 11 | failure |
| [163103621363](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621363) | 2026-12-30T07:33:20Z | 11 | success |
| [163103621914](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621914) | 2026-12-30T08:18:50Z | 11 | cancelled |
| [163131684398](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163131684398) | 2026-12-30T09:23:32Z | 12 | failure |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163035666575](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163035666575) | 2026-12-30T04:53:20Z | 6 | success |
| [163065629677](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163065629677) | 2026-12-30T06:22:14Z | 7 | success |
| [163103621238](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621238) | 2026-12-30T07:26:33Z | 6 | success |
| [163103621747](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621747) | 2026-12-30T07:46:35Z | 7 | success |
| [163103622062](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103622062) | 2026-12-30T08:12:07Z | 7 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162852647987](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162852647987) | 2026-12-29T22:53:48Z | 22 | failure |
| [162852648926](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162852648926) | 2026-12-29T23:28:27Z | 22 | failure |
| [163005267266](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163005267266) | 2026-12-30T04:21:53Z | 21 | failure |
| [163035665958](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163035665958) | 2026-12-30T05:49:47Z | 21 | failure |
| [163103621189](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621189) | 2026-12-30T08:04:39Z | 22 | success |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162852648263](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162852648263) | 2026-12-29T23:51:48Z | 12 | failure |
| [162936804391](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162936804391) | 2026-12-30T01:38:31Z | 16 | failure |
| [163005267255](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163005267255) | 2026-12-30T04:13:55Z | 13 | failure |
| [163103621282](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621282) | 2026-12-30T07:51:09Z | 13 | success |
| [163206506835](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163206506835) | 2026-12-30T11:14:23Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162936803705](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162936803705) | 2026-12-30T01:37:18Z | 11 | failure |
| [163005267607](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163005267607) | 2026-12-30T04:20:43Z | 8 | failure |
| [163103621186](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621186) | 2026-12-30T07:50:01Z | 9 | success |
| [163103622601](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103622601) | 2026-12-30T07:58:23Z | 8 | success |
| [163131683837](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163131683837) | 2026-12-30T08:52:40Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162936803212](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162936803212) | 2026-12-30T02:02:37Z | 13 | cancelled |
| [162964366673](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162964366673) | 2026-12-30T02:37:35Z | 12 | failure |
| [163005267738](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163005267738) | 2026-12-30T04:41:51Z | 13 | cancelled |
| [163103621134](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621134) | 2026-12-30T07:46:11Z | 17 | success |
| [163103622319](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103622319) | 2026-12-30T07:54:47Z | 12 | success |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162781585292](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781585292) | 2026-12-29T22:48:32Z | 11 | failure |
| [162852648301](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162852648301) | 2026-12-29T22:57:20Z | 11 | success |
| [162852649044](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162852649044) | 2026-12-30T00:58:40Z | 11 | success |
| [163089598445](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163089598445) | 2026-12-30T07:33:35Z | 11 | failure |
| [163103621819](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621819) | 2026-12-30T08:07:09Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163004810895](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/163004810895) | 2026-12-30T04:06:37Z | 3 | success |
| [163020569791](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/163020569791) | 2026-12-30T04:28:56Z | 4 | success |
| [163103621216](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621216) | 2026-12-30T07:30:24Z | 5 | success |
| [163103621804](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621804) | 2026-12-30T07:54:07Z | 7 | success |
| [163275551086](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163275551086) | 2026-12-30T13:30:04Z | 4 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162781584145](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781584145) | 2026-12-29T20:54:08Z | 11 | failure |
| [162852648186](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162852648186) | 2026-12-29T23:03:20Z | 11 | cancelled |
| [163005268402](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163005268402) | 2026-12-30T04:42:43Z | 11 | cancelled |
| [163103621118](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621118) | 2026-12-30T07:53:08Z | 11 | failure |
| [163131684034](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163131684034) | 2026-12-30T08:52:17Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163004810963](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/163004810963) | 2026-12-30T04:07:58Z | 12 | cancelled |
| [163035666218](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163035666218) | 2026-12-30T05:23:37Z | 14 | failure |
| [163065630031](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163065630031) | 2026-12-30T06:33:48Z | 13 | failure |
| [163103621240](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621240) | 2026-12-30T08:19:06Z | 13 | cancelled |
| [163206506698](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163206506698) | 2026-12-30T11:44:27Z | 13 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162781585328](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781585328) | 2026-12-29T22:50:20Z | 20 | failure |
| [162852648438](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162852648438) | 2026-12-29T22:55:21Z | 20 | success |
| [162852648962](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162852648962) | 2026-12-29T22:59:09Z | 21 | success |
| [163103621485](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621485) | 2026-12-30T07:37:47Z | 20 | success |
| [163103622238](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103622238) | 2026-12-30T07:50:59Z | 22 | success |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162852648692](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162852648692) | 2026-12-29T23:03:01Z | 17 | success |
| [162964365846](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162964365846) | 2026-12-30T02:38:08Z | 18 | failure |
| [163005267777](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163005267777) | 2026-12-30T04:42:01Z | 21 | cancelled |
| [163103621331](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621331) | 2026-12-30T07:54:04Z | 18 | failure |
| [163128451666](https://github.com/ROCm/TheRock/actions/runs/52700096097/job/163128451666) | 2026-12-30T08:17:04Z | 17 | success |

</details>

[Run 261](https://github.com/auppari81/slow-machine-detector/actions/runs/52774143078) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
