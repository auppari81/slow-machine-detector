# Slow test machine status

Generated 2026-12-20T22:26:53Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**401 distinct checks in 48 h.** Latest completion 2026-12-20T19:29:12Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 15 | 4 | 0 | 2026-12-20T18:09:19Z |
| wshctr-halobox-b13-01 | Flagged | open | 21 | 6 | 1 | 2026-12-20T18:56:28Z |
| wshctr-halobox-b48-05 | Flagged | open | 9 | 11 | 4 | 2026-12-20T19:27:56Z |
| wshsh11 | Flagged | open | 9 | 21 | 4 | 2026-12-20T18:11:49Z |
| wshsh14 | Flagged | open | 13 | 12 | 3 | 2026-12-20T17:56:48Z |
| wshsh15 | Flagged | open | 5 | 8 | 3 | 2026-12-19T08:36:43Z |
| wshsh16 | Flagged | open | 9 | 12 | 3 | 2026-12-20T19:08:22Z |
| wshsh2 | Flagged | open | 13 | 10 | 2 | 2026-12-20T18:20:22Z |
| wshsh3 | Flagged | open | 14 | 11 | 4 | 2026-12-20T18:32:54Z |
| wshsh4 | Flagged | open | 13 | 10 | 3 | 2026-12-20T17:34:04Z |
| wshsh5 | Flagged | open | 12 | 12 | 2 | 2026-12-20T18:57:44Z |
| wshsh6 | Flagged | open | 16 | 19 | 2 | 2026-12-20T18:58:32Z |
| wshsh8 | Flagged | open | 10 | 17 | 4 | 2026-12-20T19:29:12Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 39 | 1 | 0 | 2026-12-20T17:58:19Z |
| CS-ROC-DT043 | Clear | — | 23 | 1 | 0 | 2026-12-20T17:54:22Z |
| CS-RORDMZ-DT218 | Clear | — | 31 | 0 | 0 | 2026-12-20T17:59:27Z |
| CS-RORDMZ-DT238 | Clear | — | 41 | 0 | 0 | 2026-12-20T18:00:58Z |
| CS-RORDMZ-DT240 | Clear | — | 39 | 0 | 0 | 2026-12-20T18:01:15Z |
| CS-RORDMZ-DT242 | Clear | — | 34 | 0 | 0 | 2026-12-20T17:59:04Z |
| CS-RORDMZ-DT244 | Clear | — | 35 | 0 | 0 | 2026-12-20T18:05:55Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156164149043](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164149043) | 2026-12-20T10:57:44Z | 3 | success |
| [156307576168](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576168) | 2026-12-20T17:42:16Z | 4 | success |
| [156307577085](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307577085) | 2026-12-20T17:45:52Z | 4 | success |
| [156307577134](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307577134) | 2026-12-20T17:57:30Z | 3 | success |
| [156307577031](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307577031) | 2026-12-20T18:09:19Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156164148928](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164148928) | 2026-12-20T10:42:00Z | 6 | success |
| [156164149003](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164149003) | 2026-12-20T10:49:34Z | 6 | success |
| [156307576343](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576343) | 2026-12-20T17:21:40Z | 5 | success |
| [156307576470](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576470) | 2026-12-20T17:24:18Z | 5 | success |
| [156307576745](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576745) | 2026-12-20T18:56:28Z | 6 | failure |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155887586178](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586178) | 2026-12-19T18:14:35Z | 11 | success |
| [155887586762](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586762) | 2026-12-19T18:46:56Z | 11 | failure |
| [155899300786](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899300786) | 2026-12-19T20:49:12Z | 11 | failure |
| [156164149224](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164149224) | 2026-12-20T11:26:17Z | 11 | failure |
| [156307576663](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576663) | 2026-12-20T19:27:56Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155865748252](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155865748252) | 2026-12-19T17:35:54Z | 21 | failure |
| [155887586886](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586886) | 2026-12-19T20:33:55Z | 24 | failure |
| [155985881819](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155985881819) | 2026-12-20T01:24:34Z | 21 | failure |
| [156307576213](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576213) | 2026-12-20T17:37:26Z | 21 | success |
| [156307576829](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576829) | 2026-12-20T18:11:49Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155899301584](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899301584) | 2026-12-19T19:56:15Z | 13 | success |
| [155985882056](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155985882056) | 2026-12-19T23:53:18Z | 12 | failure |
| [156041105199](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/156041105199) | 2026-12-20T03:27:41Z | 13 | failure |
| [156307576025](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576025) | 2026-12-20T17:23:38Z | 12 | success |
| [156307576783](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576783) | 2026-12-20T17:56:48Z | 12 | failure |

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
| [155887586063](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586063) | 2026-12-19T18:15:47Z | 12 | success |
| [155887586838](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586838) | 2026-12-19T20:18:51Z | 12 | failure |
| [155985881943](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155985881943) | 2026-12-19T23:53:21Z | 12 | failure |
| [156164149177](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164149177) | 2026-12-20T11:28:45Z | 12 | failure |
| [156307576224](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576224) | 2026-12-20T19:08:22Z | 12 | success |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156164148795](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164148795) | 2026-12-20T11:06:57Z | 11 | failure |
| [156307576054](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576054) | 2026-12-20T17:32:27Z | 10 | success |
| [156307576942](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576942) | 2026-12-20T17:44:20Z | 10 | success |
| [156307577148](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307577148) | 2026-12-20T17:47:19Z | 10 | success |
| [156307577313](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307577313) | 2026-12-20T18:20:22Z | 10 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155887586428](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586428) | 2026-12-19T18:14:51Z | 11 | success |
| [155887586750](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586750) | 2026-12-19T18:47:48Z | 11 | failure |
| [155899300661](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899300661) | 2026-12-19T20:50:31Z | 11 | failure |
| [156164148505](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164148505) | 2026-12-20T11:08:12Z | 11 | failure |
| [156307576196](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576196) | 2026-12-20T18:32:54Z | 11 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155887586749](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586749) | 2026-12-19T18:49:47Z | 10 | success |
| [155899300768](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899300768) | 2026-12-19T20:52:43Z | 11 | failure |
| [155985882138](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155985882138) | 2026-12-20T01:23:05Z | 10 | failure |
| [156057764940](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/156057764940) | 2026-12-20T04:02:31Z | 15 | failure |
| [156307576151](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576151) | 2026-12-20T17:34:04Z | 10 | success |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155887586721](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586721) | 2026-12-19T18:20:52Z | 12 | success |
| [155887586702](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586702) | 2026-12-19T18:24:44Z | 12 | success |
| [155887586932](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586932) | 2026-12-19T18:58:13Z | 12 | failure |
| [155899300973](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899300973) | 2026-12-19T19:31:55Z | 13 | failure |
| [156307576178](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576178) | 2026-12-20T18:57:44Z | 12 | success |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156164148531](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164148531) | 2026-12-20T10:27:39Z | 20 | success |
| [156164148689](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164148689) | 2026-12-20T10:45:33Z | 19 | success |
| [156164148877](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164148877) | 2026-12-20T12:50:38Z | 20 | failure |
| [156307576158](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576158) | 2026-12-20T17:37:44Z | 19 | success |
| [156307577275](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307577275) | 2026-12-20T18:58:32Z | 19 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155804507184](https://github.com/ROCm/TheRock/actions/runs/50447527199/job/155804507184) | 2026-12-19T14:48:37Z | 17 | failure |
| [155887586225](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586225) | 2026-12-19T20:11:26Z | 16 | failure |
| [155985882143](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155985882143) | 2026-12-20T01:24:14Z | 17 | failure |
| [156307576400](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576400) | 2026-12-20T17:24:59Z | 19 | success |
| [156307576664](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576664) | 2026-12-20T19:29:12Z | 17 | failure |

</details>

[Run 112](https://github.com/auppari81/slow-machine-detector/actions/runs/50684667919) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
