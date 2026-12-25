# Slow test machine status

Generated 2026-12-25T18:51:45Z

**14 flagged** · 7 clear · 7 stale · 0 with insufficient data

**703 distinct checks in 48 h.** Latest completion 2026-12-25T17:04:57Z. This poll removed 60 repeated job IDs and 158 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 33 | 4 | 0 | 2026-12-25T14:18:14Z |
| wshctr-halobox-b13-01 | Flagged | open | 42 | 6 | 0 | 2026-12-25T12:41:21Z |
| wshctr-halobox-b48-05 | Flagged | open | 11 | 12 | 4 | 2026-12-25T12:57:23Z |
| wshsh1 | Flagged | open | 41 | 6 | 0 | 2026-12-25T12:52:46Z |
| wshsh11 | Flagged | open | 16 | 23 | 4 | 2026-12-25T17:04:57Z |
| wshsh14 | Flagged | open | 16 | 13 | 3 | 2026-12-25T13:37:30Z |
| wshsh15 | Flagged | open | 17 | 8 | 2 | 2026-12-25T11:10:08Z |
| wshsh16 | Flagged | open | 21 | 13 | 3 | 2026-12-25T17:03:56Z |
| wshsh2 | Flagged | open | 17 | 11 | 2 | 2026-12-25T14:12:51Z |
| wshsh3 | Flagged | open | 29 | 5 | 1 | 2026-12-25T14:43:19Z |
| wshsh4 | Flagged | open | 23 | 11 | 3 | 2026-12-25T11:09:10Z |
| wshsh5 | Flagged | open | 24 | 13 | 2 | 2026-12-25T15:32:40Z |
| wshsh6 | Flagged | open | 20 | 20 | 4 | 2026-12-25T11:57:46Z |
| wshsh8 | Flagged | open | 15 | 18 | 3 | 2026-12-25T15:35:07Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 50 | 1 | 0 | 2026-12-25T12:47:30Z |
| CS-ROC-DT043 | Clear | — | 54 | 1 | 2 | 2026-12-25T12:50:40Z |
| CS-RORDMZ-DT218 | Clear | — | 52 | 1 | 1 | 2026-12-25T12:53:46Z |
| CS-RORDMZ-DT238 | Clear | — | 63 | 0 | 0 | 2026-12-25T13:18:50Z |
| CS-RORDMZ-DT240 | Clear | — | 55 | 0 | 0 | 2026-12-25T11:09:41Z |
| CS-RORDMZ-DT242 | Clear | — | 52 | 1 | 0 | 2026-12-25T12:44:34Z |
| CS-RORDMZ-DT244 | Clear | — | 52 | 0 | 0 | 2026-12-25T13:53:25Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160000222980](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222980) | 2026-12-25T10:50:22Z | 4 | success |
| [160000223255](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000223255) | 2026-12-25T11:11:39Z | 4 | success |
| [160093575481](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160093575481) | 2026-12-25T12:44:27Z | 4 | success |
| [160106116885](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/160106116885) | 2026-12-25T13:14:45Z | 4 | success |
| [160120645071](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160120645071) | 2026-12-25T14:18:14Z | 5 | success |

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
| [159266058935](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266058935) | 2026-12-24T08:28:44Z | 12 | failure |
| [159468678465](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468678465) | 2026-12-24T15:30:38Z | 11 | failure |
| [159529266350](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529266350) | 2026-12-24T16:06:08Z | 12 | failure |
| [159565472581](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159565472581) | 2026-12-24T16:55:12Z | 11 | failure |
| [160093575003](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160093575003) | 2026-12-25T12:57:23Z | 12 | success |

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
| [159529265279](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265279) | 2026-12-24T15:51:44Z | 23 | failure |
| [159529267394](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529267394) | 2026-12-24T16:41:56Z | 25 | failure |
| [160000222368](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222368) | 2026-12-25T12:11:48Z | 22 | failure |
| [160093575314](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160093575314) | 2026-12-25T13:38:01Z | 23 | cancelled |
| [160152063876](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160152063876) | 2026-12-25T17:04:57Z | 22 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159468677942](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468677942) | 2026-12-24T14:01:44Z | 12 | failure |
| [159529265490](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265490) | 2026-12-24T17:19:46Z | 13 | failure |
| [160000222204](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222204) | 2026-12-25T10:33:35Z | 13 | failure |
| [160000222663](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222663) | 2026-12-25T11:26:30Z | 13 | cancelled |
| [160093575218](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160093575218) | 2026-12-25T13:37:30Z | 13 | cancelled |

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
| [160000222593](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222593) | 2026-12-25T10:40:25Z | 13 | success |
| [160000222755](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222755) | 2026-12-25T11:13:43Z | 13 | failure |
| [160093575286](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160093575286) | 2026-12-25T13:37:43Z | 13 | cancelled |
| [160120644888](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160120644888) | 2026-12-25T14:17:11Z | 13 | failure |
| [160152063821](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160152063821) | 2026-12-25T17:03:56Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159996455397](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455397) | 2026-12-25T10:26:30Z | 11 | success |
| [159996455491](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455491) | 2026-12-25T10:51:09Z | 15 | success |
| [160000223191](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000223191) | 2026-12-25T11:03:55Z | 11 | success |
| [160092661121](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/160092661121) | 2026-12-25T13:00:44Z | 11 | failure |
| [160120645856](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160120645856) | 2026-12-25T14:12:51Z | 12 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160000223008](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000223008) | 2026-12-25T11:00:24Z | 6 | success |
| [160000223015](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000223015) | 2026-12-25T11:12:56Z | 3 | success |
| [160093574927](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160093574927) | 2026-12-25T12:37:42Z | 5 | success |
| [160094031342](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160094031342) | 2026-12-25T12:49:46Z | 6 | success |
| [160120645013](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160120645013) | 2026-12-25T14:43:19Z | 2 | failure |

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
| [160000222505](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222505) | 2026-12-25T10:29:07Z | 13 | success |
| [160000222585](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222585) | 2026-12-25T12:17:09Z | 13 | success |
| [160093575130](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160093575130) | 2026-12-25T13:33:10Z | 13 | failure |
| [160120645029](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160120645029) | 2026-12-25T14:58:57Z | 13 | cancelled |
| [160152063100](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160152063100) | 2026-12-25T15:32:40Z | 12 | failure |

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
| [159392430247](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159392430247) | 2026-12-24T11:20:09Z | 17 | cancelled |
| [159529265120](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265120) | 2026-12-24T15:28:55Z | 19 | success |
| [159529266295](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529266295) | 2026-12-24T16:02:35Z | 18 | failure |
| [160093574348](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160093574348) | 2026-12-25T13:02:53Z | 18 | failure |
| [160152062630](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160152062630) | 2026-12-25T15:35:07Z | 18 | failure |

</details>

[Run 186](https://github.com/auppari81/slow-machine-detector/actions/runs/51830416075) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
