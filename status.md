# Slow test machine status

Generated 2026-12-15T15:40:50Z

**12 flagged** · 7 clear · 7 stale · 0 with insufficient data

**932 distinct checks in 48 h.** Latest completion 2026-12-15T13:43:15Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 42 | 2 | 0 | 2026-12-15T12:25:58Z |
| wshctr-halobox-b48-05 | Flagged | open | 25 | 11 | 2 | 2026-12-15T12:25:17Z |
| wshsh11 | Flagged | open | 30 | 22 | 1 | 2026-12-15T12:26:28Z |
| wshsh14 | Flagged | open | 24 | 12 | 0 | 2026-12-15T12:54:58Z |
| wshsh15 | Flagged | open | 32 | 7 | 1 | 2026-12-15T13:38:15Z |
| wshsh16 | Flagged | open | 26 | 12 | 1 | 2026-12-15T12:31:57Z |
| wshsh2 | Flagged | open | 22 | 10 | 1 | 2026-12-15T10:38:11Z |
| wshsh3 | Flagged | open | 28 | 11 | 2 | 2026-12-15T12:25:13Z |
| wshsh4 | Flagged | open | 28 | 10 | 3 | 2026-12-15T13:20:35Z |
| wshsh5 | Flagged | open | 18 | 12 | 3 | 2026-12-15T13:43:15Z |
| wshsh6 | Flagged | open | 17 | 19 | 3 | 2026-12-15T12:44:28Z |
| wshsh8 | Flagged | open | 10 | 16 | 0 | 2026-12-15T08:57:24Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 88 | 0 | 0 | 2026-12-15T12:33:09Z |
| CS-ROC-DT043 | Clear | — | 85 | 0 | 1 | 2026-12-15T12:45:10Z |
| CS-RORDMZ-DT218 | Clear | — | 91 | 0 | 0 | 2026-12-15T12:24:14Z |
| CS-RORDMZ-DT238 | Clear | — | 83 | 0 | 0 | 2026-12-15T12:31:06Z |
| CS-RORDMZ-DT240 | Clear | — | 100 | 0 | 0 | 2026-12-15T12:28:00Z |
| CS-RORDMZ-DT242 | Clear | — | 82 | 1 | 0 | 2026-12-15T12:34:30Z |
| CS-RORDMZ-DT244 | Clear | — | 101 | 1 | 0 | 2026-12-15T12:27:43Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152374656422](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656422) | 2026-12-15T08:30:59Z | 2 | success |
| [152374657478](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657478) | 2026-12-15T08:46:53Z | 2 | success |
| [152383924218](https://github.com/ROCm/TheRock/actions/runs/49485458819/job/152383924218) | 2026-12-15T08:51:59Z | 3 | success |
| [152486100044](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100044) | 2026-12-15T11:39:22Z | 2 | success |
| [152486100008](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100008) | 2026-12-15T12:25:58Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152374657407](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657407) | 2026-12-15T09:24:57Z | 12 | failure |
| [152486099993](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486099993) | 2026-12-15T11:34:33Z | 11 | success |
| [152486099995](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486099995) | 2026-12-15T11:37:29Z | 11 | success |
| [152486100172](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100172) | 2026-12-15T11:51:53Z | 12 | success |
| [152486100663](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100663) | 2026-12-15T12:25:17Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152374657401](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657401) | 2026-12-15T09:17:35Z | 23 | failure |
| [152475175111](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152475175111) | 2026-12-15T11:22:02Z | 20 | success |
| [152486100465](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100465) | 2026-12-15T12:12:17Z | 22 | success |
| [152486100978](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100978) | 2026-12-15T12:19:36Z | 22 | success |
| [152486101167](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486101167) | 2026-12-15T12:26:28Z | 21 | success |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152374657104](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657104) | 2026-12-15T08:23:25Z | 12 | success |
| [152374657233](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657233) | 2026-12-15T08:33:06Z | 12 | success |
| [152374657414](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657414) | 2026-12-15T08:41:22Z | 12 | success |
| [152374657301](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657301) | 2026-12-15T08:54:28Z | 12 | success |
| [152486100724](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100724) | 2026-12-15T12:54:58Z | 12 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152278518490](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518490) | 2026-12-15T05:30:24Z | 7 | success |
| [152374657220](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657220) | 2026-12-15T08:33:28Z | 7 | success |
| [152374657425](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657425) | 2026-12-15T08:41:58Z | 8 | success |
| [152374657573](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657573) | 2026-12-15T08:54:16Z | 8 | success |
| [152486099914](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486099914) | 2026-12-15T13:38:15Z | 7 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152063730441](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152063730441) | 2026-12-15T00:31:56Z | 12 | success |
| [152278518314](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518314) | 2026-12-15T07:09:42Z | 12 | failure |
| [152374656945](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656945) | 2026-12-15T08:25:49Z | 12 | success |
| [152374657060](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657060) | 2026-12-15T10:03:48Z | 12 | cancelled |
| [152486100735](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100735) | 2026-12-15T12:31:57Z | 12 | success |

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
| [152374657256](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657256) | 2026-12-15T08:33:38Z | 11 | success |
| [152374657326](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657326) | 2026-12-15T09:10:31Z | 11 | failure |
| [152399808489](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152399808489) | 2026-12-15T09:45:01Z | 10 | failure |
| [152486100263](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100263) | 2026-12-15T12:12:58Z | 11 | success |
| [152486100390](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100390) | 2026-12-15T12:25:13Z | 10 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152116843443](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116843443) | 2026-12-15T00:38:01Z | 11 | failure |
| [152278517866](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278517866) | 2026-12-15T05:31:27Z | 10 | failure |
| [152374656685](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656685) | 2026-12-15T08:22:44Z | 11 | success |
| [152374657484](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657484) | 2026-12-15T09:25:30Z | 10 | failure |
| [152486100309](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100309) | 2026-12-15T13:20:35Z | 10 | success |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152063732860](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152063732860) | 2026-12-15T01:26:44Z | 12 | failure |
| [152278517790](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278517790) | 2026-12-15T05:15:44Z | 13 | success |
| [152278518509](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518509) | 2026-12-15T05:30:28Z | 11 | success |
| [152374657076](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657076) | 2026-12-15T08:53:01Z | 13 | failure |
| [152486099943](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486099943) | 2026-12-15T13:43:15Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152278518363](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518363) | 2026-12-15T06:14:05Z | 19 | failure |
| [152374656969](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656969) | 2026-12-15T08:38:12Z | 18 | failure |
| [152374657346](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657346) | 2026-12-15T08:54:53Z | 19 | success |
| [152486100016](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100016) | 2026-12-15T11:40:13Z | 23 | success |
| [152486099966](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486099966) | 2026-12-15T12:44:28Z | 20 | failure |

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

[Run 31](https://github.com/auppari81/slow-machine-detector/actions/runs/49578705660) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
