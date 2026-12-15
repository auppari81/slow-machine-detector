# Slow test machine status

Generated 2026-12-15T12:01:58Z

**12 flagged** · 7 clear · 7 stale · 0 with insufficient data

**830 distinct checks in 48 h.** Latest completion 2026-12-15T10:51:35Z. This poll removed 0 repeated job IDs and 288 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 40 | 2 | 1 | 2026-12-15T08:51:59Z |
| wshctr-halobox-b48-05 | Flagged | open | 21 | 11 | 2 | 2026-12-15T09:24:57Z |
| wshsh11 | Flagged | open | 26 | 21 | 3 | 2026-12-15T09:17:35Z |
| wshsh14 | Flagged | open | 23 | 12 | 1 | 2026-12-15T08:54:28Z |
| wshsh15 | Flagged | open | 28 | 8 | 1 | 2026-12-15T08:54:16Z |
| wshsh16 | Flagged | open | 25 | 12 | 0 | 2026-12-15T10:03:48Z |
| wshsh2 | Flagged | open | 20 | 10 | 2 | 2026-12-15T10:03:43Z |
| wshsh3 | Flagged | open | 24 | 11 | 3 | 2026-12-15T09:45:01Z |
| wshsh4 | Flagged | open | 27 | 10 | 3 | 2026-12-15T09:25:30Z |
| wshsh5 | Flagged | open | 16 | 12 | 2 | 2026-12-15T08:53:01Z |
| wshsh6 | Flagged | open | 15 | 19 | 1 | 2026-12-15T08:54:53Z |
| wshsh8 | Flagged | open | 6 | 17 | 2 | 2026-12-15T08:57:24Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 77 | 1 | 0 | 2026-12-15T09:04:12Z |
| CS-ROC-DT043 | Clear | — | 77 | 1 | 1 | 2026-12-15T08:59:41Z |
| CS-RORDMZ-DT218 | Clear | — | 80 | 0 | 0 | 2026-12-15T10:51:35Z |
| CS-RORDMZ-DT238 | Clear | — | 77 | 0 | 0 | 2026-12-15T08:52:09Z |
| CS-RORDMZ-DT240 | Clear | — | 88 | 0 | 0 | 2026-12-15T08:53:07Z |
| CS-RORDMZ-DT242 | Clear | — | 70 | 1 | 0 | 2026-12-15T08:48:20Z |
| CS-RORDMZ-DT244 | Clear | — | 90 | 0 | 0 | 2026-12-15T09:06:24Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152116843458](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116843458) | 2026-12-15T00:25:20Z | 2 | success |
| [152260621787](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152260621787) | 2026-12-15T04:46:44Z | 3 | failure |
| [152374656422](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656422) | 2026-12-15T08:30:59Z | 2 | success |
| [152374657478](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657478) | 2026-12-15T08:46:53Z | 2 | success |
| [152383924218](https://github.com/ROCm/TheRock/actions/runs/49485458819/job/152383924218) | 2026-12-15T08:51:59Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152063732947](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152063732947) | 2026-12-14T23:32:42Z | 11 | success |
| [152116842896](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116842896) | 2026-12-15T00:53:43Z | 11 | success |
| [152260621733](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152260621733) | 2026-12-15T04:50:31Z | 11 | failure |
| [152374656694](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656694) | 2026-12-15T08:22:41Z | 11 | success |
| [152374657407](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657407) | 2026-12-15T09:24:57Z | 12 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152317860636](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152317860636) | 2026-12-15T07:00:14Z | 21 | failure |
| [152348698665](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152348698665) | 2026-12-15T08:04:18Z | 20 | failure |
| [152374657167](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657167) | 2026-12-15T08:25:15Z | 21 | success |
| [152374657241](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657241) | 2026-12-15T08:41:39Z | 21 | success |
| [152374657401](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657401) | 2026-12-15T09:17:35Z | 23 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152116844164](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116844164) | 2026-12-15T02:05:37Z | 13 | failure |
| [152374657104](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657104) | 2026-12-15T08:23:25Z | 12 | success |
| [152374657233](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657233) | 2026-12-15T08:33:06Z | 12 | success |
| [152374657414](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657414) | 2026-12-15T08:41:22Z | 12 | success |
| [152374657301](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657301) | 2026-12-15T08:54:28Z | 12 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152116843564](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116843564) | 2026-12-15T00:13:36Z | 7 | success |
| [152135146179](https://github.com/ROCm/TheRock/actions/runs/49350253174/job/152135146179) | 2026-12-15T00:45:01Z | 11 | failure |
| [152374657220](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657220) | 2026-12-15T08:33:28Z | 7 | success |
| [152374657425](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657425) | 2026-12-15T08:41:58Z | 8 | success |
| [152374657573](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657573) | 2026-12-15T08:54:16Z | 8 | success |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152024474629](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024474629) | 2026-12-14T22:29:20Z | 12 | success |
| [152024475341](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024475341) | 2026-12-14T22:58:22Z | 12 | success |
| [152063730441](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152063730441) | 2026-12-15T00:31:56Z | 12 | success |
| [152374656945](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656945) | 2026-12-15T08:25:49Z | 12 | success |
| [152374657060](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657060) | 2026-12-15T10:03:48Z | 12 | cancelled |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152024474843](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024474843) | 2026-12-14T23:59:50Z | 10 | success |
| [152116844051](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116844051) | 2026-12-15T02:02:59Z | 11 | failure |
| [152260623981](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152260623981) | 2026-12-15T04:51:28Z | 10 | failure |
| [152374657219](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657219) | 2026-12-15T08:32:11Z | 10 | success |
| [152374657127](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657127) | 2026-12-15T10:03:43Z | 10 | cancelled |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152024080845](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024080845) | 2026-12-14T23:28:27Z | 11 | failure |
| [152116842913](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116842913) | 2026-12-15T01:11:01Z | 11 | success |
| [152374657256](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657256) | 2026-12-15T08:33:38Z | 11 | success |
| [152374657326](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657326) | 2026-12-15T09:10:31Z | 11 | failure |
| [152399808489](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152399808489) | 2026-12-15T09:45:01Z | 10 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152024080557](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024080557) | 2026-12-14T21:32:02Z | 10 | success |
| [152024080966](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024080966) | 2026-12-14T23:34:58Z | 10 | failure |
| [152116843443](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116843443) | 2026-12-15T00:38:01Z | 11 | failure |
| [152374656685](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656685) | 2026-12-15T08:22:44Z | 11 | success |
| [152374657484](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657484) | 2026-12-15T09:25:30Z | 10 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152024475388](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024475388) | 2026-12-14T23:05:16Z | 11 | success |
| [152063731934](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152063731934) | 2026-12-14T23:19:02Z | 12 | success |
| [152063732240](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152063732240) | 2026-12-14T23:23:14Z | 12 | success |
| [152063732860](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152063732860) | 2026-12-15T01:26:44Z | 12 | failure |
| [152374657076](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657076) | 2026-12-15T08:53:01Z | 13 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152024082419](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024082419) | 2026-12-14T22:32:34Z | 18 | success |
| [152024475273](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024475273) | 2026-12-14T22:49:45Z | 19 | success |
| [152063731726](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152063731726) | 2026-12-14T23:20:37Z | 19 | success |
| [152374656969](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656969) | 2026-12-15T08:38:12Z | 18 | failure |
| [152374657346](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657346) | 2026-12-15T08:54:53Z | 19 | success |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152063731614](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152063731614) | 2026-12-14T23:10:20Z | 18 | success |
| [152063732009](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152063732009) | 2026-12-14T23:28:07Z | 17 | success |
| [152116842834](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116842834) | 2026-12-15T00:03:05Z | 17 | failure |
| [152116843730](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116843730) | 2026-12-15T00:52:11Z | 17 | failure |
| [152374656857](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656857) | 2026-12-15T08:57:24Z | 16 | success |

</details>

[Run 28](https://github.com/auppari81/slow-machine-detector/actions/runs/49531380056) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
