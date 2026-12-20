# Slow test machine status

Generated 2026-12-20T10:11:59Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**472 distinct checks in 48 h.** Latest completion 2026-12-20T07:33:53Z. This poll removed 74 repeated job IDs and 285 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 12 | 3 | 0 | 2026-12-19T20:01:50Z |
| wshctr-halobox-b13-01 | Flagged | open | 25 | 5 | 0 | 2026-12-19T23:23:51Z |
| wshctr-halobox-b48-05 | Flagged | open | 11 | 11 | 4 | 2026-12-19T20:49:12Z |
| wshsh11 | Flagged | open | 13 | 21 | 5 | 2026-12-20T01:24:34Z |
| wshsh14 | Flagged | open | 19 | 13 | 3 | 2026-12-20T03:27:41Z |
| wshsh15 | Flagged | open | 15 | 8 | 3 | 2026-12-19T08:36:43Z |
| wshsh16 | Flagged | open | 13 | 12 | 4 | 2026-12-19T23:53:21Z |
| wshsh2 | Flagged | open | 13 | 11 | 1 | 2026-12-19T20:10:54Z |
| wshsh3 | Flagged | open | 19 | 11 | 3 | 2026-12-19T20:50:31Z |
| wshsh4 | Flagged | open | 20 | 10 | 3 | 2026-12-20T04:02:31Z |
| wshsh5 | Flagged | open | 14 | 12 | 2 | 2026-12-19T19:31:55Z |
| wshsh6 | Flagged | open | 18 | 19 | 2 | 2026-12-19T23:54:30Z |
| wshsh8 | Flagged | open | 14 | 17 | 3 | 2026-12-20T01:24:14Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 44 | 1 | 0 | 2026-12-20T07:33:53Z |
| CS-ROC-DT043 | Clear | — | 24 | 1 | 1 | 2026-12-19T19:45:28Z |
| CS-RORDMZ-DT218 | Clear | — | 37 | 0 | 0 | 2026-12-20T03:05:51Z |
| CS-RORDMZ-DT238 | Clear | — | 41 | 0 | 0 | 2026-12-19T23:24:42Z |
| CS-RORDMZ-DT240 | Clear | — | 41 | 1 | 0 | 2026-12-20T03:01:58Z |
| CS-RORDMZ-DT242 | Clear | — | 41 | 1 | 0 | 2026-12-20T02:57:25Z |
| CS-RORDMZ-DT244 | Clear | — | 38 | 0 | 0 | 2026-12-19T23:28:13Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155887586396](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586396) | 2026-12-19T18:13:35Z | 4 | success |
| [155887586737](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586737) | 2026-12-19T18:33:33Z | 3 | success |
| [155887587035](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887587035) | 2026-12-19T18:56:28Z | 4 | success |
| [155899300917](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899300917) | 2026-12-19T19:14:05Z | 3 | success |
| [155899301202](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899301202) | 2026-12-19T20:01:50Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155887586722](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586722) | 2026-12-19T19:03:37Z | 5 | success |
| [155899300900](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899300900) | 2026-12-19T19:13:36Z | 6 | success |
| [155899301059](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899301059) | 2026-12-19T19:23:13Z | 5 | success |
| [155899301356](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899301356) | 2026-12-19T19:41:22Z | 5 | success |
| [155985002636](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155985002636) | 2026-12-19T23:23:51Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155698184402](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184402) | 2026-12-19T08:34:52Z | 12 | failure |
| [155804507307](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155804507307) | 2026-12-19T14:17:17Z | 11 | failure |
| [155887586178](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586178) | 2026-12-19T18:14:35Z | 11 | success |
| [155887586762](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586762) | 2026-12-19T18:46:56Z | 11 | failure |
| [155899300786](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899300786) | 2026-12-19T20:49:12Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155698184359](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184359) | 2026-12-19T08:06:56Z | 22 | failure |
| [155702052310](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155702052310) | 2026-12-19T08:41:33Z | 21 | failure |
| [155865748252](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155865748252) | 2026-12-19T17:35:54Z | 21 | failure |
| [155887586886](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586886) | 2026-12-19T20:33:55Z | 24 | failure |
| [155985881819](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155985881819) | 2026-12-20T01:24:34Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155887586317](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586317) | 2026-12-19T18:40:57Z | 12 | success |
| [155899300849](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899300849) | 2026-12-19T19:32:30Z | 13 | failure |
| [155899301584](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899301584) | 2026-12-19T19:56:15Z | 13 | success |
| [155985882056](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155985882056) | 2026-12-19T23:53:18Z | 12 | failure |
| [156041105199](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/156041105199) | 2026-12-20T03:27:41Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155581364135](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364135) | 2026-12-19T01:21:22Z | 7 | success |
| [155581364624](https://github.com/ROCm/TheRock/actions/runs/50356952951/job/155581364624) | 2026-12-19T01:26:36Z | 8 | success |
| [155620522542](https://github.com/ROCm/TheRock/actions/runs/50333115034/job/155620522542) | 2026-12-19T03:44:32Z | 8 | failure |
| [155660980252](https://github.com/ROCm/TheRock/actions/runs/50303462061/job/155660980252) | 2026-12-19T05:57:06Z | 8 | failure |
| [155698184439](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184439) | 2026-12-19T08:36:43Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155698184312](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184312) | 2026-12-19T09:35:28Z | 12 | failure |
| [155804507613](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155804507613) | 2026-12-19T15:47:59Z | 13 | failure |
| [155887586063](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586063) | 2026-12-19T18:15:47Z | 12 | success |
| [155887586838](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586838) | 2026-12-19T20:18:51Z | 12 | failure |
| [155985881943](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155985881943) | 2026-12-19T23:53:21Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155698184305](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184305) | 2026-12-19T07:37:39Z | 15 | success |
| [155698184673](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184673) | 2026-12-19T07:50:52Z | 11 | success |
| [155698184469](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184469) | 2026-12-19T07:53:51Z | 10 | success |
| [155698184610](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184610) | 2026-12-19T09:55:02Z | 10 | success |
| [155887586242](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586242) | 2026-12-19T20:10:54Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155843312025](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155843312025) | 2026-12-19T16:53:52Z | 11 | failure |
| [155887586376](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586376) | 2026-12-19T18:11:22Z | 11 | success |
| [155887586428](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586428) | 2026-12-19T18:14:51Z | 11 | success |
| [155887586750](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586750) | 2026-12-19T18:47:48Z | 11 | failure |
| [155899300661](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899300661) | 2026-12-19T20:50:31Z | 11 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155887586065](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586065) | 2026-12-19T18:22:50Z | 10 | success |
| [155887586749](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586749) | 2026-12-19T18:49:47Z | 10 | success |
| [155899300768](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899300768) | 2026-12-19T20:52:43Z | 11 | failure |
| [155985882138](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155985882138) | 2026-12-20T01:23:05Z | 10 | failure |
| [156057764940](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/156057764940) | 2026-12-20T04:02:31Z | 15 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155887585800](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887585800) | 2026-12-19T18:17:46Z | 13 | success |
| [155887586721](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586721) | 2026-12-19T18:20:52Z | 12 | success |
| [155887586702](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586702) | 2026-12-19T18:24:44Z | 12 | success |
| [155887586932](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586932) | 2026-12-19T18:58:13Z | 12 | failure |
| [155899300973](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899300973) | 2026-12-19T19:31:55Z | 13 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155887587270](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887587270) | 2026-12-19T19:01:40Z | 20 | success |
| [155899300822](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899300822) | 2026-12-19T19:14:20Z | 19 | success |
| [155899301132](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899301132) | 2026-12-19T19:19:17Z | 19 | success |
| [155899301233](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899301233) | 2026-12-19T21:23:15Z | 19 | failure |
| [155985881948](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155985881948) | 2026-12-19T23:54:30Z | 19 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155698184595](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184595) | 2026-12-19T07:58:26Z | 17 | success |
| [155698184694](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155698184694) | 2026-12-19T08:14:56Z | 17 | success |
| [155804507184](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155804507184) | 2026-12-19T14:48:37Z | 17 | failure |
| [155887586225](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586225) | 2026-12-19T20:11:26Z | 16 | failure |
| [155985882143](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155985882143) | 2026-12-20T01:24:14Z | 17 | failure |

</details>

[Run 104](https://github.com/auppari81/slow-machine-detector/actions/runs/50609667209) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
