# Slow test machine status

Generated 2026-12-30T05:10:03Z

**13 flagged** · 7 clear · 8 stale · 0 with insufficient data

**824 distinct checks in 48 h.** Latest completion 2026-12-29T22:50:20Z. This poll removed 69 repeated job IDs and 231 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 35 | 4 | 0 | 2026-12-29T21:08:10Z |
| wshctr-halobox-b48-05 | Flagged | open | 19 | 12 | 2 | 2026-12-29T20:55:25Z |
| wshsh1 | Flagged | open | 70 | 7 | 0 | 2026-12-29T20:51:28Z |
| wshsh11 | Flagged | open | 25 | 22 | 1 | 2026-12-29T21:02:11Z |
| wshsh14 | Flagged | open | 25 | 13 | 2 | 2026-12-29T22:48:36Z |
| wshsh15 | Flagged | open | 23 | 7 | 3 | 2026-12-29T21:18:42Z |
| wshsh16 | Flagged | open | 20 | 13 | 3 | 2026-12-29T21:18:07Z |
| wshsh2 | Flagged | open | 24 | 11 | 4 | 2026-12-29T22:48:32Z |
| wshsh3 | Flagged | open | 36 | 4 | 1 | 2026-12-29T20:53:18Z |
| wshsh4 | Flagged | open | 23 | 11 | 2 | 2026-12-29T20:54:08Z |
| wshsh5 | Flagged | open | 25 | 13 | 3 | 2026-12-29T20:51:26Z |
| wshsh6 | Flagged | open | 21 | 20 | 3 | 2026-12-29T22:50:20Z |
| wshsh8 | Flagged | open | 14 | 17 | 3 | 2026-12-29T21:20:59Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshctr-halobox-b13-01 | Stale | open | 0 | 5 | 1 | 2026-12-26T10:47:09Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 67 | 1 | 0 | 2026-12-29T20:52:49Z |
| CS-ROC-DT043 | Clear | — | 67 | 1 | 0 | 2026-12-29T20:54:58Z |
| CS-RORDMZ-DT218 | Clear | — | 74 | 1 | 0 | 2026-12-29T21:02:45Z |
| CS-RORDMZ-DT238 | Clear | — | 61 | 1 | 0 | 2026-12-29T21:08:33Z |
| CS-RORDMZ-DT240 | Clear | — | 63 | 0 | 0 | 2026-12-29T20:55:38Z |
| CS-RORDMZ-DT242 | Clear | — | 66 | 1 | 0 | 2026-12-29T20:56:09Z |
| CS-RORDMZ-DT244 | Clear | — | 66 | 0 | 0 | 2026-12-29T20:55:31Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162722952188](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722952188) | 2026-12-29T19:35:19Z | 5 | success |
| [162781582461](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781582461) | 2026-12-29T20:21:58Z | 4 | success |
| [162781583674](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781583674) | 2026-12-29T20:31:07Z | 4 | success |
| [162781585190](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781585190) | 2026-12-29T20:43:16Z | 4 | success |
| [162781585344](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781585344) | 2026-12-29T21:08:10Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162542361637](https://github.com/ROCm/TheRock/actions/runs/52513401679/job/162542361637) | 2026-12-29T16:02:09Z | 12 | failure |
| [162616307499](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307499) | 2026-12-29T16:36:54Z | 12 | cancelled |
| [162664665885](https://github.com/ROCm/TheRock/actions/runs/52513401679/job/162664665885) | 2026-12-29T18:49:01Z | 11 | cancelled |
| [162722951262](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722951262) | 2026-12-29T18:52:45Z | 11 | success |
| [162722951816](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722951816) | 2026-12-29T20:55:25Z | 12 | failure |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162722951862](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722951862) | 2026-12-29T19:00:53Z | 6 | success |
| [162722952021](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722952021) | 2026-12-29T19:12:08Z | 7 | success |
| [162722952133](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722952133) | 2026-12-29T19:34:03Z | 7 | success |
| [162781583138](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781583138) | 2026-12-29T20:39:47Z | 7 | success |
| [162781585333](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781585333) | 2026-12-29T20:51:28Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162722951147](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722951147) | 2026-12-29T19:28:57Z | 24 | failure |
| [162781583542](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781583542) | 2026-12-29T20:22:48Z | 22 | success |
| [162781583800](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781583800) | 2026-12-29T20:26:30Z | 21 | success |
| [162781584248](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781584248) | 2026-12-29T20:43:35Z | 22 | success |
| [162781585447](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781585447) | 2026-12-29T21:02:11Z | 24 | success |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162546054789](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054789) | 2026-12-29T15:25:50Z | 13 | success |
| [162616307470](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307470) | 2026-12-29T16:08:16Z | 13 | success |
| [162616308236](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616308236) | 2026-12-29T16:37:09Z | 13 | cancelled |
| [162722950681](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722950681) | 2026-12-29T20:45:16Z | 13 | failure |
| [162781585402](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781585402) | 2026-12-29T22:48:36Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162616307385](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307385) | 2026-12-29T16:09:11Z | 7 | success |
| [162616308079](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616308079) | 2026-12-29T16:37:03Z | 8 | cancelled |
| [162644328415](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162644328415) | 2026-12-29T18:42:38Z | 7 | failure |
| [162722951330](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722951330) | 2026-12-29T19:15:38Z | 8 | failure |
| [162722952635](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722952635) | 2026-12-29T21:18:42Z | 7 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162616308322](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616308322) | 2026-12-29T16:37:09Z | 12 | cancelled |
| [162644326402](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162644326402) | 2026-12-29T17:41:01Z | 13 | failure |
| [162720920931](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162720920931) | 2026-12-29T18:41:47Z | 13 | success |
| [162722951266](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722951266) | 2026-12-29T19:15:02Z | 12 | failure |
| [162722952499](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722952499) | 2026-12-29T21:18:07Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162546054518](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546054518) | 2026-12-29T16:06:12Z | 11 | failure |
| [162616307953](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307953) | 2026-12-29T16:32:45Z | 11 | success |
| [162644327525](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162644327525) | 2026-12-29T17:12:03Z | 11 | failure |
| [162722950766](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722950766) | 2026-12-29T20:45:11Z | 13 | failure |
| [162781585292](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781585292) | 2026-12-29T22:48:32Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162616306810](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616306810) | 2026-12-29T16:27:58Z | 4 | failure |
| [162664664901](https://github.com/ROCm/TheRock/actions/runs/52513401679/job/162664664901) | 2026-12-29T17:49:57Z | 3 | success |
| [162722951043](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722951043) | 2026-12-29T19:36:29Z | 4 | success |
| [162781583444](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781583444) | 2026-12-29T20:41:23Z | 3 | success |
| [162781585376](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781585376) | 2026-12-29T20:53:18Z | 4 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162616307346](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307346) | 2026-12-29T16:08:12Z | 11 | success |
| [162616308200](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616308200) | 2026-12-29T16:37:00Z | 11 | cancelled |
| [162722951101](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722951101) | 2026-12-29T19:45:04Z | 12 | failure |
| [162781582906](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781582906) | 2026-12-29T20:21:13Z | 11 | success |
| [162781584145](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781584145) | 2026-12-29T20:54:08Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162616308435](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616308435) | 2026-12-29T16:33:19Z | 12 | success |
| [162644327159](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162644327159) | 2026-12-29T17:41:13Z | 13 | failure |
| [162722950448](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722950448) | 2026-12-29T19:19:09Z | 13 | failure |
| [162779560383](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162779560383) | 2026-12-29T20:18:02Z | 14 | success |
| [162781583539](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781583539) | 2026-12-29T20:51:26Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162616307845](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307845) | 2026-12-29T16:13:20Z | 20 | success |
| [162616307915](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162616307915) | 2026-12-29T16:37:19Z | 20 | cancelled |
| [162644326289](https://github.com/ROCm/TheRock/actions/runs/52542471192/job/162644326289) | 2026-12-29T17:12:20Z | 20 | failure |
| [162722950670](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722950670) | 2026-12-29T20:45:50Z | 19 | failure |
| [162781585328](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781585328) | 2026-12-29T22:50:20Z | 20 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162332969859](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332969859) | 2026-12-29T08:11:03Z | 18 | success |
| [162332971149](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332971149) | 2026-12-29T08:15:46Z | 17 | success |
| [162546055206](https://github.com/ROCm/TheRock/actions/runs/52511858915/job/162546055206) | 2026-12-29T17:16:58Z | 17 | failure |
| [162722950637](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/162722950637) | 2026-12-29T20:45:39Z | 17 | failure |
| [162781585133](https://github.com/ROCm/TheRock/actions/runs/52592501213/job/162781585133) | 2026-12-29T21:20:59Z | 18 | failure |

</details>

[Run 255](https://github.com/auppari81/slow-machine-detector/actions/runs/52681983646) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
