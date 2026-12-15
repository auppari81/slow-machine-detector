# Slow test machine status

Generated 2026-12-15T19:54:21Z

**12 flagged** · 7 clear · 7 stale · 0 with insufficient data

**975 distinct checks in 48 h.** Latest completion 2026-12-15T17:59:52Z. This poll removed 0 repeated job IDs and 138 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 45 | 2 | 0 | 2026-12-15T14:29:10Z |
| wshctr-halobox-b48-05 | Flagged | open | 27 | 11 | 3 | 2026-12-15T17:59:52Z |
| wshsh11 | Flagged | open | 33 | 21 | 3 | 2026-12-15T17:59:47Z |
| wshsh14 | Flagged | open | 25 | 12 | 1 | 2026-12-15T17:21:49Z |
| wshsh15 | Flagged | open | 33 | 7 | 2 | 2026-12-15T15:09:56Z |
| wshsh16 | Flagged | open | 27 | 12 | 1 | 2026-12-15T14:35:08Z |
| wshsh2 | Flagged | open | 26 | 10 | 2 | 2026-12-15T17:21:38Z |
| wshsh3 | Flagged | open | 26 | 11 | 3 | 2026-12-15T16:43:45Z |
| wshsh4 | Flagged | open | 28 | 10 | 1 | 2026-12-15T14:33:48Z |
| wshsh5 | Flagged | open | 20 | 12 | 5 | 2026-12-15T16:39:35Z |
| wshsh6 | Flagged | open | 17 | 19 | 3 | 2026-12-15T16:40:35Z |
| wshsh8 | Flagged | open | 13 | 16 | 1 | 2026-12-15T17:58:10Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 89 | 1 | 0 | 2026-12-15T16:23:16Z |
| CS-ROC-DT043 | Clear | — | 88 | 1 | 1 | 2026-12-15T16:26:51Z |
| CS-RORDMZ-DT218 | Clear | — | 99 | 1 | 2 | 2026-12-15T16:53:09Z |
| CS-RORDMZ-DT238 | Clear | — | 85 | 0 | 0 | 2026-12-15T16:53:33Z |
| CS-RORDMZ-DT240 | Clear | — | 104 | 0 | 0 | 2026-12-15T16:17:25Z |
| CS-RORDMZ-DT242 | Clear | — | 87 | 0 | 0 | 2026-12-15T14:29:45Z |
| CS-RORDMZ-DT244 | Clear | — | 103 | 0 | 0 | 2026-12-15T14:34:07Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152557532879](https://github.com/ROCm/TheRock/actions/runs/49537186068/job/152557532879) | 2026-12-15T13:30:51Z | 3 | success |
| [152569020030](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020030) | 2026-12-15T13:45:07Z | 2 | success |
| [152569020561](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020561) | 2026-12-15T13:51:16Z | 2 | success |
| [152569020870](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020870) | 2026-12-15T14:13:02Z | 2 | success |
| [152569021913](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569021913) | 2026-12-15T14:29:10Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152486099995](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486099995) | 2026-12-15T11:37:29Z | 11 | success |
| [152486100172](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100172) | 2026-12-15T11:51:53Z | 12 | success |
| [152486100663](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100663) | 2026-12-15T12:25:17Z | 11 | failure |
| [152569020340](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020340) | 2026-12-15T15:42:22Z | 11 | failure |
| [152747158243](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152747158243) | 2026-12-15T17:59:52Z | 12 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152486100978](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100978) | 2026-12-15T12:19:36Z | 22 | success |
| [152486101167](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486101167) | 2026-12-15T12:26:28Z | 21 | success |
| [152569020351](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020351) | 2026-12-15T15:45:59Z | 21 | failure |
| [152684705568](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152684705568) | 2026-12-15T16:41:04Z | 21 | failure |
| [152747160379](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152747160379) | 2026-12-15T17:59:47Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152374657233](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657233) | 2026-12-15T08:33:06Z | 12 | success |
| [152374657414](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657414) | 2026-12-15T08:41:22Z | 12 | success |
| [152374657301](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657301) | 2026-12-15T08:54:28Z | 12 | success |
| [152486100724](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100724) | 2026-12-15T12:54:58Z | 12 | success |
| [152718487919](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152718487919) | 2026-12-15T17:21:49Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152374657425](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657425) | 2026-12-15T08:41:58Z | 8 | success |
| [152374657573](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657573) | 2026-12-15T08:54:16Z | 8 | success |
| [152486099914](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486099914) | 2026-12-15T13:38:15Z | 7 | failure |
| [152569020161](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020161) | 2026-12-15T14:07:06Z | 7 | success |
| [152569021115](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569021115) | 2026-12-15T15:09:56Z | 7 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152374656945](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656945) | 2026-12-15T08:25:49Z | 12 | success |
| [152374657060](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657060) | 2026-12-15T10:03:48Z | 12 | cancelled |
| [152486100735](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100735) | 2026-12-15T12:31:57Z | 12 | success |
| [152569020725](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020725) | 2026-12-15T14:17:53Z | 12 | failure |
| [152569021834](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569021834) | 2026-12-15T14:35:08Z | 12 | success |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152422810508](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152422810508) | 2026-12-15T10:38:11Z | 10 | failure |
| [152569019955](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569019955) | 2026-12-15T13:38:48Z | 10 | success |
| [152569020397](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020397) | 2026-12-15T13:42:08Z | 10 | success |
| [152569020268](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020268) | 2026-12-15T13:56:48Z | 10 | success |
| [152718487620](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152718487620) | 2026-12-15T17:21:38Z | 10 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152374657326](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657326) | 2026-12-15T09:10:31Z | 11 | failure |
| [152399808489](https://github.com/ROCm/TheRock/actions/runs/49378395693/job/152399808489) | 2026-12-15T09:45:01Z | 10 | failure |
| [152486100263](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100263) | 2026-12-15T12:12:58Z | 11 | success |
| [152486100390](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100390) | 2026-12-15T12:25:13Z | 10 | success |
| [152684706086](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152684706086) | 2026-12-15T16:43:45Z | 15 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152374656685](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656685) | 2026-12-15T08:22:44Z | 11 | success |
| [152374657484](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657484) | 2026-12-15T09:25:30Z | 10 | failure |
| [152486100309](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100309) | 2026-12-15T13:20:35Z | 10 | success |
| [152569020667](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020667) | 2026-12-15T14:19:58Z | 11 | success |
| [152569022619](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569022619) | 2026-12-15T14:33:48Z | 10 | success |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152374657076](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657076) | 2026-12-15T08:53:01Z | 13 | failure |
| [152486099943](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486099943) | 2026-12-15T13:43:15Z | 12 | failure |
| [152569020606](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020606) | 2026-12-15T14:16:30Z | 12 | failure |
| [152569020972](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020972) | 2026-12-15T14:49:47Z | 12 | failure |
| [152684705091](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152684705091) | 2026-12-15T16:39:35Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152374656969](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656969) | 2026-12-15T08:38:12Z | 18 | failure |
| [152374657346](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374657346) | 2026-12-15T08:54:53Z | 19 | success |
| [152486100016](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486100016) | 2026-12-15T11:40:13Z | 23 | success |
| [152486099966](https://github.com/ROCm/TheRock/actions/runs/49512975032/job/152486099966) | 2026-12-15T12:44:28Z | 20 | failure |
| [152684705276](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152684705276) | 2026-12-15T16:40:35Z | 19 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152278518519](https://github.com/ROCm/TheRock/actions/runs/49451169240/job/152278518519) | 2026-12-15T05:34:52Z | 16 | success |
| [152374656857](https://github.com/ROCm/TheRock/actions/runs/49485477002/job/152374656857) | 2026-12-15T08:57:24Z | 16 | success |
| [152569020253](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020253) | 2026-12-15T13:46:47Z | 17 | success |
| [152569020782](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152569020782) | 2026-12-15T14:25:19Z | 16 | success |
| [152747158126](https://github.com/ROCm/TheRock/actions/runs/49536147815/job/152747158126) | 2026-12-15T17:58:10Z | 16 | failure |

</details>

[Run 33](https://github.com/auppari81/slow-machine-detector/actions/runs/49629860381) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
