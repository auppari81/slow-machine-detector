# Slow test machine status

Generated 2026-12-27T10:43:08Z

**14 flagged** · 7 clear · 7 stale · 0 with insufficient data

**219 distinct checks in 48 h.** Latest completion 2026-12-27T09:58:11Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 12 | 4 | 0 | 2026-12-26T11:17:06Z |
| wshctr-halobox-b13-01 | Flagged | open | 11 | 5 | 1 | 2026-12-26T10:47:09Z |
| wshctr-halobox-b48-05 | Flagged | open | 4 | 11 | 1 | 2026-12-26T09:43:29Z |
| wshsh1 | Flagged | open | 15 | 6 | 0 | 2026-12-27T09:57:45Z |
| wshsh11 | Flagged | open | 8 | 22 | 0 | 2026-12-26T10:49:52Z |
| wshsh14 | Flagged | open | 4 | 13 | 2 | 2026-12-27T09:58:11Z |
| wshsh15 | Flagged | open | 2 | 8 | 3 | 2026-12-27T07:26:18Z |
| wshsh16 | Flagged | open | 5 | 13 | 3 | 2026-12-26T08:45:03Z |
| wshsh2 | Flagged | open | 9 | 11 | 0 | 2026-12-26T10:39:32Z |
| wshsh3 | Flagged | open | 14 | 3 | 0 | 2026-12-27T09:54:33Z |
| wshsh4 | Flagged | open | 5 | 11 | 2 | 2026-12-27T09:57:21Z |
| wshsh5 | Flagged | open | 8 | 12 | 2 | 2026-12-27T09:57:58Z |
| wshsh6 | Flagged | open | 3 | 20 | 5 | 2026-12-26T11:39:43Z |
| wshsh8 | Flagged | open | 3 | 18 | 3 | 2026-12-26T08:27:40Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 13 | 1 | 0 | 2026-12-27T09:57:39Z |
| CS-ROC-DT043 | Clear | — | 12 | 1 | 0 | 2026-12-27T09:57:36Z |
| CS-RORDMZ-DT218 | Clear | — | 21 | 1 | 0 | 2026-12-27T09:57:37Z |
| CS-RORDMZ-DT238 | Clear | — | 24 | 1 | 0 | 2026-12-27T09:57:32Z |
| CS-RORDMZ-DT240 | Clear | — | 15 | 0 | 0 | 2026-12-27T09:57:28Z |
| CS-RORDMZ-DT242 | Clear | — | 17 | 1 | 0 | 2026-12-27T09:57:36Z |
| CS-RORDMZ-DT244 | Clear | — | 14 | 1 | 0 | 2026-12-27T09:57:34Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160530448762](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530448762) | 2026-12-26T09:57:35Z | 4 | success |
| [160528934632](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934632) | 2026-12-26T10:18:05Z | 4 | success |
| [160530448823](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530448823) | 2026-12-26T10:32:14Z | 4 | success |
| [160530449372](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449372) | 2026-12-26T10:35:38Z | 5 | success |
| [160530449434](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449434) | 2026-12-26T11:17:06Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160530448818](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530448818) | 2026-12-26T10:04:06Z | 6 | success |
| [160530448864](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530448864) | 2026-12-26T10:10:13Z | 5 | success |
| [160530449030](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449030) | 2026-12-26T10:20:59Z | 6 | success |
| [160530448993](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530448993) | 2026-12-26T10:27:46Z | 5 | failure |
| [160530448990](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530448990) | 2026-12-26T10:47:09Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159565472581](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159565472581) | 2026-12-24T16:55:12Z | 11 | failure |
| [160093575003](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160093575003) | 2026-12-25T12:57:23Z | 12 | success |
| [160528933772](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528933772) | 2026-12-26T09:23:48Z | 11 | success |
| [160528934095](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934095) | 2026-12-26T09:40:50Z | 11 | success |
| [160528934545](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934545) | 2026-12-26T09:43:29Z | 12 | success |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160530448945](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530448945) | 2026-12-26T10:36:46Z | 6 | success |
| [161048165302](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165302) | 2026-12-27T09:33:18Z | 6 | success |
| [161048165344](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165344) | 2026-12-27T09:38:34Z | 6 | success |
| [161048165408](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165408) | 2026-12-27T09:49:18Z | 6 | success |
| [161048165481](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165481) | 2026-12-27T09:57:45Z | 6 | cancelled |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160528933745](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528933745) | 2026-12-26T09:19:22Z | 23 | success |
| [160530448922](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530448922) | 2026-12-26T10:13:46Z | 22 | success |
| [160528934748](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934748) | 2026-12-26T10:20:01Z | 25 | success |
| [160530449073](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449073) | 2026-12-26T10:29:52Z | 21 | success |
| [160530449018](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449018) | 2026-12-26T10:49:52Z | 22 | success |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160000222204](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222204) | 2026-12-25T10:33:35Z | 13 | failure |
| [160000222663](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222663) | 2026-12-25T11:26:30Z | 13 | cancelled |
| [160093575218](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160093575218) | 2026-12-25T13:37:30Z | 13 | cancelled |
| [160530449057](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449057) | 2026-12-26T11:06:22Z | 13 | failure |
| [161048165391](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165391) | 2026-12-27T09:58:11Z | 13 | cancelled |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159529267132](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529267132) | 2026-12-24T16:22:38Z | 8 | failure |
| [159994329797](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159994329797) | 2026-12-25T08:25:40Z | 8 | success |
| [160000222496](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222496) | 2026-12-25T10:37:01Z | 8 | success |
| [159996455633](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455633) | 2026-12-25T11:10:08Z | 8 | failure |
| [160997005045](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160997005045) | 2026-12-27T07:26:18Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160000222755](https://github.com/ROCm/TheRock/actions/runs/51744642651/job/160000222755) | 2026-12-25T11:13:43Z | 13 | failure |
| [160093575286](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160093575286) | 2026-12-25T13:37:43Z | 13 | cancelled |
| [160120644888](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160120644888) | 2026-12-25T14:17:11Z | 13 | failure |
| [160152063821](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160152063821) | 2026-12-25T17:03:56Z | 12 | failure |
| [160530448682](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530448682) | 2026-12-26T08:45:03Z | 13 | success |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160528934033](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934033) | 2026-12-26T09:42:24Z | 11 | success |
| [160530448707](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530448707) | 2026-12-26T09:46:16Z | 11 | success |
| [160528934554](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934554) | 2026-12-26T10:16:15Z | 11 | success |
| [160528934752](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934752) | 2026-12-26T10:24:27Z | 11 | success |
| [160530449025](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449025) | 2026-12-26T10:39:32Z | 10 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160528934117](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934117) | 2026-12-26T09:40:31Z | 3 | success |
| [160530448842](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530448842) | 2026-12-26T10:07:39Z | 6 | success |
| [160528934719](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934719) | 2026-12-26T10:31:44Z | 6 | success |
| [160530449148](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449148) | 2026-12-26T10:36:34Z | 3 | success |
| [161048165411](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165411) | 2026-12-27T09:54:33Z | 3 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159996455589](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455589) | 2026-12-25T11:09:10Z | 11 | success |
| [160528933686](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528933686) | 2026-12-26T08:55:11Z | 11 | success |
| [160528934277](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934277) | 2026-12-26T10:34:10Z | 11 | failure |
| [160530449455](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449455) | 2026-12-26T10:37:32Z | 11 | failure |
| [161048165215](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165215) | 2026-12-27T09:57:21Z | 11 | cancelled |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160152063100](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160152063100) | 2026-12-25T15:32:40Z | 12 | failure |
| [160530449254](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449254) | 2026-12-26T11:35:26Z | 13 | failure |
| [161048165239](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165239) | 2026-12-27T09:44:50Z | 14 | success |
| [161048165536](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165536) | 2026-12-27T09:54:04Z | 12 | success |
| [161048165534](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165534) | 2026-12-27T09:57:58Z | 12 | cancelled |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159468678187](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468678187) | 2026-12-24T14:02:26Z | 20 | failure |
| [159529264903](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529264903) | 2026-12-24T16:20:44Z | 20 | failure |
| [159996455226](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455226) | 2026-12-25T11:57:46Z | 21 | failure |
| [160528934690](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934690) | 2026-12-26T10:35:26Z | 20 | failure |
| [160530449353](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449353) | 2026-12-26T11:39:43Z | 21 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159529265120](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265120) | 2026-12-24T15:28:55Z | 19 | success |
| [159529266295](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529266295) | 2026-12-24T16:02:35Z | 18 | failure |
| [160093574348](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160093574348) | 2026-12-25T13:02:53Z | 18 | failure |
| [160152062630](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/160152062630) | 2026-12-25T15:35:07Z | 18 | failure |
| [160526988997](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160526988997) | 2026-12-26T08:27:40Z | 17 | success |

</details>

[Run 213](https://github.com/auppari81/slow-machine-detector/actions/runs/52096506324) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
