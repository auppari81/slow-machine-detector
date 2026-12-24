# Slow test machine status

Generated 2026-12-24T14:52:41Z

**14 flagged** · 7 clear · 7 stale · 0 with insufficient data

**1,111 distinct checks in 48 h.** Latest completion 2026-12-24T13:22:57Z. This poll removed 0 repeated job IDs and 226 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 46 | 3 | 0 | 2026-12-24T12:21:10Z |
| wshctr-halobox-b13-01 | Flagged | open | 70 | 5 | 0 | 2026-12-24T08:27:39Z |
| wshctr-halobox-b48-05 | Flagged | open | 23 | 11 | 3 | 2026-12-24T08:28:44Z |
| wshsh1 | Flagged | open | 38 | 6 | 0 | 2026-12-24T12:09:40Z |
| wshsh11 | Flagged | open | 28 | 21 | 3 | 2026-12-24T12:19:44Z |
| wshsh14 | Flagged | open | 32 | 12 | 2 | 2026-12-24T09:30:39Z |
| wshsh15 | Flagged | open | 27 | 8 | 1 | 2026-12-24T11:42:32Z |
| wshsh16 | Flagged | open | 31 | 13 | 0 | 2026-12-24T11:46:10Z |
| wshsh2 | Flagged | open | 26 | 10 | 3 | 2026-12-24T11:42:33Z |
| wshsh3 | Flagged | open | 18 | 6 | 0 | 2026-12-24T08:27:50Z |
| wshsh4 | Flagged | open | 32 | 11 | 0 | 2026-12-24T11:06:05Z |
| wshsh5 | Flagged | open | 34 | 12 | 3 | 2026-12-24T12:46:49Z |
| wshsh6 | Flagged | open | 36 | 21 | 1 | 2026-12-24T13:22:57Z |
| wshsh8 | Flagged | open | 26 | 17 | 0 | 2026-12-24T11:20:09Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 84 | 0 | 0 | 2026-12-24T11:19:02Z |
| CS-ROC-DT043 | Clear | — | 82 | 1 | 1 | 2026-12-24T12:57:42Z |
| CS-RORDMZ-DT218 | Clear | — | 92 | 0 | 0 | 2026-12-24T10:30:58Z |
| CS-RORDMZ-DT238 | Clear | — | 90 | 1 | 0 | 2026-12-24T08:13:25Z |
| CS-RORDMZ-DT240 | Clear | — | 103 | 0 | 0 | 2026-12-24T11:14:38Z |
| CS-RORDMZ-DT242 | Clear | — | 105 | 1 | 0 | 2026-12-24T10:28:16Z |
| CS-RORDMZ-DT244 | Clear | — | 88 | 0 | 0 | 2026-12-24T10:26:25Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159266059210](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266059210) | 2026-12-24T07:42:21Z | 3 | success |
| [159266059673](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266059673) | 2026-12-24T07:45:35Z | 4 | success |
| [159266059546](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266059546) | 2026-12-24T07:56:44Z | 3 | success |
| [159278885772](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885772) | 2026-12-24T08:19:59Z | 3 | success |
| [159412826473](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159412826473) | 2026-12-24T12:21:10Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159266058735](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266058735) | 2026-12-24T07:44:12Z | 5 | success |
| [159266060133](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266060133) | 2026-12-24T07:50:16Z | 6 | success |
| [159278885175](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885175) | 2026-12-24T07:57:23Z | 5 | success |
| [159278885786](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885786) | 2026-12-24T08:07:53Z | 5 | success |
| [159278886251](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886251) | 2026-12-24T08:27:39Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158912899102](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912899102) | 2026-12-23T22:29:02Z | 11 | failure |
| [158996587578](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996587578) | 2026-12-23T22:31:05Z | 11 | success |
| [158996588319](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996588319) | 2026-12-24T00:33:17Z | 11 | failure |
| [159266058268](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266058268) | 2026-12-24T07:26:30Z | 11 | success |
| [159266058935](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266058935) | 2026-12-24T08:28:44Z | 12 | failure |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159266059270](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266059270) | 2026-12-24T07:55:36Z | 5 | success |
| [159278885624](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885624) | 2026-12-24T08:06:42Z | 6 | success |
| [159278886063](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886063) | 2026-12-24T08:12:38Z | 6 | success |
| [159278886463](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886463) | 2026-12-24T08:21:39Z | 5 | success |
| [159415012747](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159415012747) | 2026-12-24T12:09:40Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159134516603](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/159134516603) | 2026-12-24T03:18:44Z | 22 | failure |
| [159266057393](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266057393) | 2026-12-24T07:17:04Z | 21 | success |
| [159266058154](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266058154) | 2026-12-24T07:35:13Z | 21 | success |
| [159266059036](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266059036) | 2026-12-24T09:40:00Z | 21 | failure |
| [159412825656](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159412825656) | 2026-12-24T12:19:44Z | 24 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158944794264](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794264) | 2026-12-23T21:41:25Z | 16 | success |
| [158996585897](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996585897) | 2026-12-23T23:25:30Z | 12 | failure |
| [159179054227](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/159179054227) | 2026-12-24T04:55:01Z | 12 | cancelled |
| [159266058125](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266058125) | 2026-12-24T07:27:34Z | 12 | success |
| [159266059040](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266059040) | 2026-12-24T09:30:39Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158996588215](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996588215) | 2026-12-23T23:10:24Z | 8 | success |
| [158996587180](https://github.com/ROCm/TheRock/actions/runs/51437555515/job/158996587180) | 2026-12-23T23:14:08Z | 8 | success |
| [159130975880](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/159130975880) | 2026-12-24T04:37:22Z | 8 | failure |
| [159359401594](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159359401594) | 2026-12-24T11:04:47Z | 8 | cancelled |
| [159393008399](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159393008399) | 2026-12-24T11:42:32Z | 7 | cancelled |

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
| [159266057205](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266057205) | 2026-12-24T07:37:25Z | 10 | success |
| [159266059401](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266059401) | 2026-12-24T08:10:33Z | 10 | failure |
| [159278886491](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886491) | 2026-12-24T09:13:39Z | 10 | failure |
| [159356725740](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159356725740) | 2026-12-24T10:35:55Z | 11 | failure |
| [159393007595](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159393007595) | 2026-12-24T11:42:33Z | 10 | cancelled |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159266058465](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266058465) | 2026-12-24T07:26:21Z | 6 | success |
| [159266058907](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266058907) | 2026-12-24T07:52:06Z | 6 | success |
| [159278885461](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885461) | 2026-12-24T07:56:39Z | 6 | success |
| [159278885687](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885687) | 2026-12-24T08:08:20Z | 6 | success |
| [159278886397](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886397) | 2026-12-24T08:27:50Z | 5 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159278885376](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885376) | 2026-12-24T07:59:26Z | 11 | success |
| [159278885983](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885983) | 2026-12-24T08:03:06Z | 11 | success |
| [159278885850](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885850) | 2026-12-24T08:06:42Z | 10 | success |
| [159278886072](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886072) | 2026-12-24T10:03:48Z | 11 | cancelled |
| [159356726328](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159356726328) | 2026-12-24T11:06:05Z | 11 | cancelled |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158996953615](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158996953615) | 2026-12-23T23:30:47Z | 12 | failure |
| [159130693897](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/159130693897) | 2026-12-24T04:34:51Z | 12 | failure |
| [159266058705](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266058705) | 2026-12-24T09:29:26Z | 13 | failure |
| [159356726906](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159356726906) | 2026-12-24T11:06:18Z | 12 | cancelled |
| [159412824978](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159412824978) | 2026-12-24T12:46:49Z | 12 | cancelled |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159179054216](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/159179054216) | 2026-12-24T04:55:18Z | 23 | cancelled |
| [159278885922](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885922) | 2026-12-24T08:35:05Z | 20 | success |
| [159359401369](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159359401369) | 2026-12-24T11:05:07Z | 23 | cancelled |
| [159393007003](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159393007003) | 2026-12-24T11:42:47Z | 21 | cancelled |
| [159446724870](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159446724870) | 2026-12-24T13:22:57Z | 20 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159266059031](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266059031) | 2026-12-24T07:33:50Z | 17 | success |
| [159266059302](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266059302) | 2026-12-24T07:45:23Z | 17 | success |
| [159278885145](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885145) | 2026-12-24T08:23:25Z | 18 | success |
| [159356726423](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159356726423) | 2026-12-24T11:06:23Z | 17 | cancelled |
| [159392430247](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159392430247) | 2026-12-24T11:20:09Z | 17 | cancelled |

</details>

[Run 168](https://github.com/auppari81/slow-machine-detector/actions/runs/51605797414) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
