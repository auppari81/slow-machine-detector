# Slow test machine status

Generated 2026-12-28T09:04:32Z

**13 flagged** · 7 clear · 7 stale · 1 with insufficient data

**206 distinct checks in 48 h.** Latest completion 2026-12-28T07:58:09Z. This poll removed 51 repeated job IDs and 246 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 10 | 4 | 0 | 2026-12-28T07:58:09Z |
| wshctr-halobox-b13-01 | Flagged | open | 5 | 5 | 1 | 2026-12-26T10:47:09Z |
| wshctr-halobox-b48-05 | Flagged | open | 5 | 11 | 2 | 2026-12-28T07:33:35Z |
| wshsh1 | Flagged | open | 15 | 6 | 0 | 2026-12-27T11:45:18Z |
| wshsh11 | Flagged | open | 5 | 22 | 0 | 2026-12-26T10:49:52Z |
| wshsh14 | Flagged | open | 7 | 13 | 3 | 2026-12-28T06:14:14Z |
| wshsh16 | Flagged | open | 5 | 13 | 1 | 2026-12-27T12:14:26Z |
| wshsh2 | Flagged | open | 7 | 11 | 1 | 2026-12-27T12:08:03Z |
| wshsh3 | Flagged | open | 9 | 3 | 0 | 2026-12-27T12:05:24Z |
| wshsh4 | Flagged | open | 4 | 11 | 3 | 2026-12-27T12:30:43Z |
| wshsh5 | Flagged | open | 8 | 12 | 1 | 2026-12-28T06:53:22Z |
| wshsh6 | Flagged | open | 4 | 20 | 3 | 2026-12-27T11:54:27Z |
| wshsh8 | Flagged | open | 4 | 17 | 1 | 2026-12-27T11:44:01Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshsh15 | Insufficient data | open | 1 | 8 | 3 | 2026-12-27T07:26:18Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 15 | 0 | 0 | 2026-12-28T04:01:26Z |
| CS-ROC-DT043 | Clear | — | 14 | 1 | 0 | 2026-12-27T11:48:26Z |
| CS-RORDMZ-DT218 | Clear | — | 20 | 1 | 0 | 2026-12-28T04:10:48Z |
| CS-RORDMZ-DT238 | Clear | — | 20 | 1 | 0 | 2026-12-27T11:42:45Z |
| CS-RORDMZ-DT240 | Clear | — | 16 | 0 | 0 | 2026-12-28T03:57:31Z |
| CS-RORDMZ-DT242 | Clear | — | 17 | 1 | 0 | 2026-12-27T11:46:10Z |
| CS-RORDMZ-DT244 | Clear | — | 15 | 1 | 0 | 2026-12-27T11:59:05Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160530449434](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449434) | 2026-12-26T11:17:06Z | 5 | success |
| [160996693612](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160996693612) | 2026-12-27T07:10:35Z | 4 | success |
| [161099076899](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099076899) | 2026-12-27T11:43:58Z | 4 | success |
| [161483562630](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161483562630) | 2026-12-28T04:05:00Z | 4 | success |
| [161581883101](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161581883101) | 2026-12-28T07:58:09Z | 9 | success |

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
| [160528933772](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528933772) | 2026-12-26T09:23:48Z | 11 | success |
| [160528934095](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934095) | 2026-12-26T09:40:50Z | 11 | success |
| [160528934545](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934545) | 2026-12-26T09:43:29Z | 12 | success |
| [161099076997](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099076997) | 2026-12-27T11:47:24Z | 11 | failure |
| [161558101135](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161558101135) | 2026-12-28T07:33:35Z | 11 | failure |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161048165344](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165344) | 2026-12-27T09:38:34Z | 6 | success |
| [161048165408](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165408) | 2026-12-27T09:49:18Z | 6 | success |
| [161048165481](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165481) | 2026-12-27T09:57:45Z | 6 | cancelled |
| [161099076840](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099076840) | 2026-12-27T11:23:04Z | 7 | success |
| [161099077445](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077445) | 2026-12-27T11:45:18Z | 6 | success |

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
| [161099076851](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099076851) | 2026-12-27T11:23:51Z | 13 | success |
| [161099077341](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077341) | 2026-12-27T11:37:07Z | 13 | success |
| [161099077670](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077670) | 2026-12-27T12:10:20Z | 12 | failure |
| [161483562898](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161483562898) | 2026-12-28T04:31:09Z | 12 | failure |
| [161524716292](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161524716292) | 2026-12-28T06:14:14Z | 13 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161097908112](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161097908112) | 2026-12-27T11:15:20Z | 13 | success |
| [161099077109](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077109) | 2026-12-27T11:19:26Z | 13 | success |
| [161099077291](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077291) | 2026-12-27T11:32:49Z | 13 | success |
| [161099077522](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077522) | 2026-12-27T11:41:10Z | 13 | success |
| [161099077021](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077021) | 2026-12-27T12:14:26Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160528934554](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934554) | 2026-12-26T10:16:15Z | 11 | success |
| [160528934752](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934752) | 2026-12-26T10:24:27Z | 11 | success |
| [160530449025](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449025) | 2026-12-26T10:39:32Z | 10 | success |
| [161099076799](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099076799) | 2026-12-27T11:31:39Z | 11 | success |
| [161099077456](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077456) | 2026-12-27T12:08:03Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160528934719](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934719) | 2026-12-26T10:31:44Z | 6 | success |
| [160530449148](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449148) | 2026-12-26T10:36:34Z | 3 | success |
| [161048165411](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165411) | 2026-12-27T09:54:33Z | 3 | success |
| [161099076724](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099076724) | 2026-12-27T11:37:11Z | 3 | success |
| [161099077642](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077642) | 2026-12-27T12:05:24Z | 3 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160528933686](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528933686) | 2026-12-26T08:55:11Z | 11 | success |
| [160528934277](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934277) | 2026-12-26T10:34:10Z | 11 | failure |
| [160530449455](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449455) | 2026-12-26T10:37:32Z | 11 | failure |
| [161048165215](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165215) | 2026-12-27T09:57:21Z | 11 | cancelled |
| [161099077482](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077482) | 2026-12-27T12:30:43Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161048165534](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165534) | 2026-12-27T09:57:58Z | 12 | cancelled |
| [161099077126](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077126) | 2026-12-27T11:19:18Z | 12 | success |
| [161099077216](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077216) | 2026-12-27T11:33:30Z | 13 | success |
| [161099077537](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077537) | 2026-12-27T12:04:00Z | 12 | success |
| [161540348616](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161540348616) | 2026-12-28T06:53:22Z | 13 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159996455226](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455226) | 2026-12-25T11:57:46Z | 21 | failure |
| [160528934690](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934690) | 2026-12-26T10:35:26Z | 20 | failure |
| [160530449353](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449353) | 2026-12-26T11:39:43Z | 21 | failure |
| [160996693732](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160996693732) | 2026-12-27T06:30:22Z | 20 | success |
| [161099076903](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099076903) | 2026-12-27T11:54:27Z | 19 | success |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160526988997](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160526988997) | 2026-12-26T08:27:40Z | 17 | success |
| [160996694294](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160996694294) | 2026-12-27T06:56:05Z | 19 | failure |
| [161099076900](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099076900) | 2026-12-27T11:26:38Z | 17 | success |
| [161099077133](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077133) | 2026-12-27T11:40:29Z | 17 | success |
| [161099077651](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077651) | 2026-12-27T11:44:01Z | 17 | success |

</details>

[Run 228](https://github.com/auppari81/slow-machine-detector/actions/runs/52259277405) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
