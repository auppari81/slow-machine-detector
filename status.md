# Slow test machine status

Generated 2026-12-25T16:56:29Z

**14 flagged** · 7 clear · 7 stale · 0 with insufficient data

**757 distinct checks in 48 h.** Latest completion 2026-12-25T13:18:50Z. This poll removed 65 repeated job IDs and 235 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 35 | 4 | 0 | 2026-12-25T13:14:45Z |
| wshctr-halobox-b13-01 | Flagged | open | 46 | 6 | 0 | 2026-12-25T12:41:21Z |
| wshctr-halobox-b48-05 | Flagged | open | 13 | 11 | 4 | 2026-12-24T16:55:12Z |
| wshsh1 | Flagged | open | 46 | 6 | 0 | 2026-12-25T12:52:46Z |
| wshsh11 | Flagged | open | 15 | 23 | 4 | 2026-12-25T12:11:48Z |
| wshsh14 | Flagged | open | 18 | 13 | 4 | 2026-12-25T11:26:30Z |
| wshsh15 | Flagged | open | 18 | 8 | 2 | 2026-12-25T11:10:08Z |
| wshsh16 | Flagged | open | 22 | 13 | 2 | 2026-12-25T11:13:43Z |
| wshsh2 | Flagged | open | 17 | 11 | 2 | 2026-12-25T13:00:44Z |
| wshsh3 | Flagged | open | 27 | 6 | 0 | 2026-12-25T12:49:46Z |
| wshsh4 | Flagged | open | 24 | 11 | 3 | 2026-12-25T11:09:10Z |
| wshsh5 | Flagged | open | 22 | 13 | 1 | 2026-12-25T12:17:09Z |
| wshsh6 | Flagged | open | 22 | 20 | 4 | 2026-12-25T11:57:46Z |
| wshsh8 | Flagged | open | 15 | 18 | 1 | 2026-12-24T16:02:35Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 56 | 1 | 0 | 2026-12-25T11:11:56Z |
| CS-ROC-DT043 | Clear | — | 59 | 1 | 2 | 2026-12-25T12:50:40Z |
| CS-RORDMZ-DT218 | Clear | — | 56 | 1 | 0 | 2026-12-25T11:05:03Z |
| CS-RORDMZ-DT238 | Clear | — | 69 | 0 | 0 | 2026-12-25T13:18:50Z |
| CS-RORDMZ-DT240 | Clear | — | 60 | 0 | 0 | 2026-12-25T11:09:41Z |
| CS-RORDMZ-DT242 | Clear | — | 59 | 0 | 0 | 2026-12-25T12:44:34Z |
| CS-RORDMZ-DT244 | Clear | — | 58 | 0 | 0 | 2026-12-25T11:07:16Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160000222747](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222747) | 2026-12-25T10:35:40Z | 7 | success |
| [160000222622](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222622) | 2026-12-25T10:46:22Z | 4 | success |
| [160000222980](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222980) | 2026-12-25T10:50:22Z | 4 | success |
| [160000223255](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000223255) | 2026-12-25T11:11:39Z | 4 | success |
| [160106116885](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/160106116885) | 2026-12-25T13:14:45Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160000222907](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222907) | 2026-12-25T10:50:16Z | 6 | success |
| [160000222795](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222795) | 2026-12-25T10:57:07Z | 5 | success |
| [160000223412](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000223412) | 2026-12-25T11:07:18Z | 6 | success |
| [160092442710](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/160092442710) | 2026-12-25T12:34:56Z | 5 | success |
| [160094030952](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160094030952) | 2026-12-25T12:41:21Z | 6 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159266058268](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266058268) | 2026-12-24T07:26:30Z | 11 | success |
| [159266058935](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266058935) | 2026-12-24T08:28:44Z | 12 | failure |
| [159468678465](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468678465) | 2026-12-24T15:30:38Z | 11 | failure |
| [159529266350](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529266350) | 2026-12-24T16:06:08Z | 12 | failure |
| [159565472581](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159565472581) | 2026-12-24T16:55:12Z | 11 | failure |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159996455516](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455516) | 2026-12-25T10:23:17Z | 6 | success |
| [160000222511](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222511) | 2026-12-25T10:30:50Z | 6 | success |
| [160000222856](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222856) | 2026-12-25T10:39:07Z | 6 | success |
| [160000222734](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222734) | 2026-12-25T11:04:25Z | 6 | success |
| [160092660225](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/160092660225) | 2026-12-25T12:52:46Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159412825656](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159412825656) | 2026-12-24T12:19:44Z | 24 | failure |
| [159468677801](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468677801) | 2026-12-24T14:04:26Z | 21 | success |
| [159529265279](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265279) | 2026-12-24T15:51:44Z | 23 | failure |
| [159529267394](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529267394) | 2026-12-24T16:41:56Z | 25 | failure |
| [160000222368](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222368) | 2026-12-25T12:11:48Z | 22 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159266059040](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266059040) | 2026-12-24T09:30:39Z | 12 | failure |
| [159468677942](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468677942) | 2026-12-24T14:01:44Z | 12 | failure |
| [159529265490](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265490) | 2026-12-24T17:19:46Z | 13 | failure |
| [160000222204](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222204) | 2026-12-25T10:33:35Z | 13 | failure |
| [160000222663](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222663) | 2026-12-25T11:26:30Z | 13 | cancelled |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159529266693](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529266693) | 2026-12-24T15:49:39Z | 8 | success |
| [159529267132](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529267132) | 2026-12-24T16:22:38Z | 8 | failure |
| [159994329797](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159994329797) | 2026-12-25T08:25:40Z | 8 | success |
| [160000222496](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222496) | 2026-12-25T10:37:01Z | 8 | success |
| [159996455633](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455633) | 2026-12-25T11:10:08Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159996455131](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455131) | 2026-12-25T10:27:45Z | 13 | failure |
| [159996455619](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455619) | 2026-12-25T10:30:43Z | 14 | success |
| [159996455625](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455625) | 2026-12-25T10:35:09Z | 12 | success |
| [160000222593](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222593) | 2026-12-25T10:40:25Z | 13 | success |
| [160000222755](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222755) | 2026-12-25T11:13:43Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159529265391](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265391) | 2026-12-24T17:20:00Z | 11 | failure |
| [159996455397](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455397) | 2026-12-25T10:26:30Z | 11 | success |
| [159996455491](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455491) | 2026-12-25T10:51:09Z | 15 | success |
| [160000223191](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000223191) | 2026-12-25T11:03:55Z | 11 | success |
| [160092661121](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/160092661121) | 2026-12-25T13:00:44Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160000222362](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222362) | 2026-12-25T10:39:33Z | 6 | success |
| [160000222713](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222713) | 2026-12-25T10:46:24Z | 6 | success |
| [160000223008](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000223008) | 2026-12-25T11:00:24Z | 6 | success |
| [160000223015](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000223015) | 2026-12-25T11:12:56Z | 3 | success |
| [160094031342](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160094031342) | 2026-12-25T12:49:46Z | 6 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159529265003](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265003) | 2026-12-24T16:19:30Z | 11 | failure |
| [159565473179](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159565473179) | 2026-12-24T16:54:52Z | 10 | failure |
| [159996455001](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455001) | 2026-12-25T09:50:41Z | 11 | failure |
| [160000222541](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222541) | 2026-12-25T10:38:15Z | 11 | success |
| [159996455589](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455589) | 2026-12-25T11:09:10Z | 11 | success |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159529265507](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265507) | 2026-12-24T17:19:50Z | 12 | failure |
| [160000222272](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222272) | 2026-12-25T10:10:16Z | 13 | success |
| [159996455303](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455303) | 2026-12-25T10:24:54Z | 13 | success |
| [160000222505](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222505) | 2026-12-25T10:29:07Z | 13 | success |
| [160000222585](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222585) | 2026-12-25T12:17:09Z | 13 | success |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159393007003](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159393007003) | 2026-12-24T11:42:47Z | 21 | cancelled |
| [159446724870](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159446724870) | 2026-12-24T13:22:57Z | 20 | failure |
| [159468678187](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468678187) | 2026-12-24T14:02:26Z | 20 | failure |
| [159529264903](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529264903) | 2026-12-24T16:20:44Z | 20 | failure |
| [159996455226](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455226) | 2026-12-25T11:57:46Z | 21 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159278885145](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885145) | 2026-12-24T08:23:25Z | 18 | success |
| [159356726423](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159356726423) | 2026-12-24T11:06:23Z | 17 | cancelled |
| [159392430247](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159392430247) | 2026-12-24T11:20:09Z | 17 | cancelled |
| [159529265120](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265120) | 2026-12-24T15:28:55Z | 19 | success |
| [159529266295](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529266295) | 2026-12-24T16:02:35Z | 18 | failure |

</details>

[Run 185](https://github.com/auppari81/slow-machine-detector/actions/runs/51815730399) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
