# Slow test machine status

Generated 2026-12-22T20:32:23Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**688 distinct checks in 48 h.** Latest completion 2026-12-22T18:51:44Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 28 | 3 | 0 | 2026-12-22T17:57:34Z |
| wshctr-halobox-b13-01 | Flagged | open | 28 | 5 | 1 | 2026-12-22T18:51:44Z |
| wshctr-halobox-b48-05 | Flagged | open | 20 | 11 | 2 | 2026-12-22T18:17:42Z |
| wshsh11 | Flagged | open | 18 | 21 | 2 | 2026-12-22T13:06:00Z |
| wshsh14 | Flagged | open | 21 | 12 | 3 | 2026-12-22T17:30:56Z |
| wshsh15 | Flagged | open | 21 | 7 | 2 | 2026-12-22T17:25:22Z |
| wshsh16 | Flagged | open | 23 | 12 | 1 | 2026-12-22T17:50:35Z |
| wshsh2 | Flagged | open | 20 | 11 | 1 | 2026-12-22T17:54:35Z |
| wshsh3 | Flagged | open | 21 | 11 | 1 | 2026-12-22T14:58:36Z |
| wshsh4 | Flagged | open | 24 | 11 | 4 | 2026-12-22T14:10:29Z |
| wshsh5 | Flagged | open | 25 | 12 | 4 | 2026-12-22T17:30:26Z |
| wshsh6 | Flagged | open | 19 | 20 | 2 | 2026-12-22T17:33:23Z |
| wshsh8 | Flagged | open | 18 | 17 | 2 | 2026-12-22T12:38:04Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 55 | 0 | 0 | 2026-12-22T17:24:42Z |
| CS-ROC-DT043 | Clear | — | 57 | 1 | 1 | 2026-12-22T17:39:27Z |
| CS-RORDMZ-DT218 | Clear | — | 47 | 1 | 0 | 2026-12-22T17:22:30Z |
| CS-RORDMZ-DT238 | Clear | — | 61 | 0 | 0 | 2026-12-22T17:24:20Z |
| CS-RORDMZ-DT240 | Clear | — | 59 | 1 | 0 | 2026-12-22T17:38:32Z |
| CS-RORDMZ-DT242 | Clear | — | 60 | 1 | 0 | 2026-12-22T17:30:38Z |
| CS-RORDMZ-DT244 | Clear | — | 63 | 0 | 0 | 2026-12-22T17:25:27Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157628629086](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628629086) | 2026-12-22T13:20:43Z | 3 | success |
| [157846761827](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846761827) | 2026-12-22T16:57:11Z | 3 | success |
| [157846762627](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762627) | 2026-12-22T17:08:09Z | 3 | success |
| [157846762053](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762053) | 2026-12-22T17:20:03Z | 4 | success |
| [157846763482](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846763482) | 2026-12-22T17:57:34Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157755779747](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157755779747) | 2026-12-22T15:12:01Z | 5 | success |
| [157846762796](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762796) | 2026-12-22T17:03:22Z | 5 | success |
| [157846762804](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762804) | 2026-12-22T17:09:42Z | 5 | success |
| [157846762844](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762844) | 2026-12-22T17:19:37Z | 6 | success |
| [157846763385](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846763385) | 2026-12-22T18:51:44Z | 5 | failure |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157628627361](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628627361) | 2026-12-22T12:26:46Z | 11 | success |
| [157628628809](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628628809) | 2026-12-22T12:31:27Z | 11 | success |
| [157653864996](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157653864996) | 2026-12-22T13:15:16Z | 11 | failure |
| [157846762069](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762069) | 2026-12-22T17:15:09Z | 11 | success |
| [157846763165](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846763165) | 2026-12-22T18:17:42Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157215265266](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265266) | 2026-12-22T00:22:58Z | 22 | failure |
| [157333915558](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157333915558) | 2026-12-22T05:08:31Z | 21 | cancelled |
| [157628626660](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628626660) | 2026-12-22T12:18:42Z | 21 | success |
| [157628627732](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628627732) | 2026-12-22T12:29:37Z | 21 | success |
| [157628628551](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628628551) | 2026-12-22T13:06:00Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157628626629](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628626629) | 2026-12-22T12:13:31Z | 12 | success |
| [157628627608](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628627608) | 2026-12-22T14:18:02Z | 12 | failure |
| [157724765531](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157724765531) | 2026-12-22T14:54:46Z | 12 | failure |
| [157846761978](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846761978) | 2026-12-22T16:57:49Z | 17 | success |
| [157846762601](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762601) | 2026-12-22T17:30:56Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157544221514](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157544221514) | 2026-12-22T12:24:58Z | 7 | failure |
| [157628628787](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628628787) | 2026-12-22T12:59:01Z | 7 | failure |
| [157692241048](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157692241048) | 2026-12-22T14:19:26Z | 7 | cancelled |
| [157846762538](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762538) | 2026-12-22T16:57:32Z | 8 | success |
| [157846762777](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762777) | 2026-12-22T17:25:22Z | 8 | success |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157653865478](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157653865478) | 2026-12-22T13:34:43Z | 12 | cancelled |
| [157733072835](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157733072835) | 2026-12-22T14:50:02Z | 12 | success |
| [157755778469](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157755778469) | 2026-12-22T15:15:38Z | 12 | cancelled |
| [157846762783](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762783) | 2026-12-22T17:16:23Z | 12 | success |
| [157846763246](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846763246) | 2026-12-22T17:50:35Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157628627197](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628627197) | 2026-12-22T12:28:30Z | 11 | success |
| [157628628821](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628628821) | 2026-12-22T12:59:28Z | 11 | success |
| [157733075210](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157733075210) | 2026-12-22T14:58:45Z | 11 | cancelled |
| [157846762551](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762551) | 2026-12-22T17:18:37Z | 12 | success |
| [157846762698](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762698) | 2026-12-22T17:54:35Z | 10 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157544221021](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157544221021) | 2026-12-22T10:37:14Z | 11 | failure |
| [157544220938](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157544220938) | 2026-12-22T10:39:41Z | 10 | success |
| [157628626933](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628626933) | 2026-12-22T12:32:17Z | 15 | success |
| [157653857866](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157653857866) | 2026-12-22T13:34:31Z | 11 | cancelled |
| [157733075583](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157733075583) | 2026-12-22T14:58:36Z | 11 | cancelled |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157544221486](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157544221486) | 2026-12-22T12:00:03Z | 14 | failure |
| [157626113501](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157626113501) | 2026-12-22T12:04:10Z | 10 | success |
| [157628627403](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628627403) | 2026-12-22T12:38:39Z | 11 | failure |
| [157653865258](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157653865258) | 2026-12-22T13:15:20Z | 11 | failure |
| [157692242248](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157692242248) | 2026-12-22T14:10:29Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157544221420](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157544221420) | 2026-12-22T10:30:15Z | 13 | failure |
| [157544222406](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157544222406) | 2026-12-22T12:33:44Z | 12 | failure |
| [157755938145](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157755938145) | 2026-12-22T15:34:45Z | 12 | failure |
| [157846762109](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762109) | 2026-12-22T16:57:01Z | 12 | success |
| [157846762469](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762469) | 2026-12-22T17:30:26Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157544220843](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157544220843) | 2026-12-22T10:08:55Z | 20 | success |
| [157544221937](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157544221937) | 2026-12-22T10:14:35Z | 21 | success |
| [157544221343](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157544221343) | 2026-12-22T10:48:53Z | 20 | failure |
| [157846762081](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762081) | 2026-12-22T16:58:59Z | 20 | success |
| [157846762387](https://github.com/ROCm/TheRock/actions/runs/51099353338/job/157846762387) | 2026-12-22T17:33:23Z | 20 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157215265776](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157215265776) | 2026-12-22T00:49:21Z | 17 | success |
| [157296715342](https://github.com/ROCm/TheRock/actions/runs/50916466795/job/157296715342) | 2026-12-22T02:55:10Z | 17 | failure |
| [157544221917](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157544221917) | 2026-12-22T10:13:29Z | 17 | success |
| [157544221609](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157544221609) | 2026-12-22T10:47:27Z | 17 | failure |
| [157628626696](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157628626696) | 2026-12-22T12:38:04Z | 17 | success |

</details>

[Run 141](https://github.com/auppari81/slow-machine-detector/actions/runs/51162340413) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
