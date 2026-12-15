# Slow test machine status

Generated 2026-12-15T13:46:51Z

**12 flagged** · 7 clear · 7 stale · 0 with insufficient data

**872 distinct checks in 48 h.** Latest completion 2026-12-15T11:43:08Z. This poll removed 0 repeated job IDs and 93 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 40 | 3 | 0 | 2026-12-15T08:51:59Z |
| wshctr-halobox-b48-05 | Flagged | open | 21 | 11 | 2 | 2026-12-15T09:24:57Z |
| wshsh11 | Flagged | open | 26 | 21 | 3 | 2026-12-15T09:17:35Z |
| wshsh14 | Flagged | open | 23 | 12 | 1 | 2026-12-15T08:54:28Z |
| wshsh15 | Flagged | open | 31 | 7 | 0 | 2026-12-15T08:54:16Z |
| wshsh16 | Flagged | open | 25 | 12 | 1 | 2026-12-15T10:03:48Z |
| wshsh2 | Flagged | open | 22 | 10 | 1 | 2026-12-15T10:38:11Z |
| wshsh3 | Flagged | open | 26 | 11 | 3 | 2026-12-15T09:45:01Z |
| wshsh4 | Flagged | open | 27 | 10 | 4 | 2026-12-15T09:25:30Z |
| wshsh5 | Flagged | open | 17 | 12 | 2 | 2026-12-15T08:53:01Z |
| wshsh6 | Flagged | open | 15 | 19 | 2 | 2026-12-15T08:54:53Z |
| wshsh8 | Flagged | open | 10 | 16 | 0 | 2026-12-15T08:57:24Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 80 | 1 | 0 | 2026-12-15T10:26:19Z |
| CS-ROC-DT043 | Clear | — | 79 | 1 | 1 | 2026-12-15T11:10:37Z |
| CS-RORDMZ-DT218 | Clear | — | 84 | 0 | 0 | 2026-12-15T10:51:35Z |
| CS-RORDMZ-DT238 | Clear | — | 80 | 1 | 0 | 2026-12-15T11:43:08Z |
| CS-RORDMZ-DT240 | Clear | — | 95 | 0 | 0 | 2026-12-15T11:36:02Z |
| CS-RORDMZ-DT242 | Clear | — | 76 | 1 | 0 | 2026-12-15T08:48:20Z |
| CS-RORDMZ-DT244 | Clear | — | 95 | 1 | 0 | 2026-12-15T10:40:08Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152278518153](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518153) | 2026-12-15T05:13:56Z | 3 | success |
| [152278518479](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518479) | 2026-12-15T05:35:54Z | 3 | success |
| [152374656422](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656422) | 2026-12-15T08:30:59Z | 2 | success |
| [152374657478](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657478) | 2026-12-15T08:46:53Z | 2 | success |
| [152383924218](https://github.com/ROCm/TheRock/actions/runs/49485458819/job/152383924218) | 2026-12-15T08:51:59Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152116842896](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116842896) | 2026-12-15T00:53:43Z | 11 | success |
| [152260621733](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152260621733) | 2026-12-15T04:50:31Z | 11 | failure |
| [152278517739](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278517739) | 2026-12-15T05:28:34Z | 11 | success |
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
| [152278518303](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518303) | 2026-12-15T07:09:51Z | 12 | failure |
| [152374657104](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657104) | 2026-12-15T08:23:25Z | 12 | success |
| [152374657233](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657233) | 2026-12-15T08:33:06Z | 12 | success |
| [152374657414](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657414) | 2026-12-15T08:41:22Z | 12 | success |
| [152374657301](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657301) | 2026-12-15T08:54:28Z | 12 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152278518338](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518338) | 2026-12-15T05:16:30Z | 7 | success |
| [152278518490](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518490) | 2026-12-15T05:30:24Z | 7 | success |
| [152374657220](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657220) | 2026-12-15T08:33:28Z | 7 | success |
| [152374657425](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657425) | 2026-12-15T08:41:58Z | 8 | success |
| [152374657573](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657573) | 2026-12-15T08:54:16Z | 8 | success |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152024475341](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024475341) | 2026-12-14T22:58:22Z | 12 | success |
| [152063730441](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152063730441) | 2026-12-15T00:31:56Z | 12 | success |
| [152278518314](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518314) | 2026-12-15T07:09:42Z | 12 | failure |
| [152374656945](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656945) | 2026-12-15T08:25:49Z | 12 | success |
| [152374657060](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657060) | 2026-12-15T10:03:48Z | 12 | cancelled |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152278517533](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278517533) | 2026-12-15T05:06:07Z | 14 | success |
| [152278518337](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518337) | 2026-12-15T05:31:31Z | 10 | success |
| [152374657219](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657219) | 2026-12-15T08:32:11Z | 10 | success |
| [152374657127](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657127) | 2026-12-15T10:03:43Z | 10 | cancelled |
| [152422810508](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152422810508) | 2026-12-15T10:38:11Z | 10 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152278517676](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278517676) | 2026-12-15T05:01:53Z | 11 | success |
| [152278518091](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518091) | 2026-12-15T06:04:34Z | 11 | failure |
| [152374657256](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657256) | 2026-12-15T08:33:38Z | 11 | success |
| [152374657326](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657326) | 2026-12-15T09:10:31Z | 11 | failure |
| [152399808489](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152399808489) | 2026-12-15T09:45:01Z | 10 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152024080966](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024080966) | 2026-12-14T23:34:58Z | 10 | failure |
| [152116843443](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116843443) | 2026-12-15T00:38:01Z | 11 | failure |
| [152278517866](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278517866) | 2026-12-15T05:31:27Z | 10 | failure |
| [152374656685](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656685) | 2026-12-15T08:22:44Z | 11 | success |
| [152374657484](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657484) | 2026-12-15T09:25:30Z | 10 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152063732240](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152063732240) | 2026-12-14T23:23:14Z | 12 | success |
| [152063732860](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152063732860) | 2026-12-15T01:26:44Z | 12 | failure |
| [152278517790](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278517790) | 2026-12-15T05:15:44Z | 13 | success |
| [152278518509](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518509) | 2026-12-15T05:30:28Z | 11 | success |
| [152374657076](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657076) | 2026-12-15T08:53:01Z | 13 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152024475273](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024475273) | 2026-12-14T22:49:45Z | 19 | success |
| [152063731726](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152063731726) | 2026-12-14T23:20:37Z | 19 | success |
| [152278518363](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518363) | 2026-12-15T06:14:05Z | 19 | failure |
| [152374656969](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656969) | 2026-12-15T08:38:12Z | 18 | failure |
| [152374657346](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657346) | 2026-12-15T08:54:53Z | 19 | success |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152276911923](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152276911923) | 2026-12-15T04:58:20Z | 16 | success |
| [152278517898](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278517898) | 2026-12-15T05:09:19Z | 16 | success |
| [152278517971](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278517971) | 2026-12-15T05:19:30Z | 16 | success |
| [152278518519](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518519) | 2026-12-15T05:34:52Z | 16 | success |
| [152374656857](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656857) | 2026-12-15T08:57:24Z | 16 | success |

</details>

[Run 30](https://github.com/auppari81/slow-machine-detector/actions/runs/49553235429) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
