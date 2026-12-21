# Slow test machine status

Generated 2026-12-21T06:32:30Z

**12 flagged** · 7 clear · 7 stale · 1 with insufficient data

**436 distinct checks in 48 h.** Latest completion 2026-12-21T04:56:09Z. This poll removed 60 repeated job IDs and 54 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 18 | 4 | 0 | 2026-12-20T20:43:50Z |
| wshctr-halobox-b13-01 | Flagged | open | 20 | 6 | 1 | 2026-12-21T04:35:33Z |
| wshctr-halobox-b48-05 | Flagged | open | 7 | 11 | 4 | 2026-12-20T19:27:56Z |
| wshsh11 | Flagged | open | 10 | 21 | 2 | 2026-12-21T01:41:14Z |
| wshsh14 | Flagged | open | 14 | 12 | 2 | 2026-12-20T21:40:27Z |
| wshsh16 | Flagged | open | 9 | 12 | 4 | 2026-12-20T21:36:43Z |
| wshsh2 | Flagged | open | 15 | 11 | 3 | 2026-12-21T01:15:41Z |
| wshsh3 | Flagged | open | 12 | 11 | 4 | 2026-12-20T19:42:39Z |
| wshsh4 | Flagged | open | 13 | 11 | 2 | 2026-12-21T01:39:38Z |
| wshsh5 | Flagged | open | 13 | 13 | 3 | 2026-12-21T04:54:06Z |
| wshsh6 | Flagged | open | 17 | 19 | 4 | 2026-12-21T04:56:09Z |
| wshsh8 | Flagged | open | 9 | 17 | 4 | 2026-12-20T22:18:23Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshsh15 | Insufficient data | open | 1 | 8 | 3 | 2026-12-19T08:36:43Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 41 | 1 | 0 | 2026-12-20T22:34:37Z |
| CS-ROC-DT043 | Clear | — | 28 | 0 | 1 | 2026-12-21T04:30:34Z |
| CS-RORDMZ-DT218 | Clear | — | 41 | 1 | 0 | 2026-12-21T01:12:18Z |
| CS-RORDMZ-DT238 | Clear | — | 47 | 0 | 1 | 2026-12-20T21:53:32Z |
| CS-RORDMZ-DT240 | Clear | — | 45 | 0 | 0 | 2026-12-21T04:38:08Z |
| CS-RORDMZ-DT242 | Clear | — | 42 | 1 | 0 | 2026-12-21T04:34:52Z |
| CS-RORDMZ-DT244 | Clear | — | 34 | 1 | 0 | 2026-12-20T20:53:23Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156313006294](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006294) | 2026-12-20T18:18:21Z | 4 | success |
| [156313006515](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006515) | 2026-12-20T18:38:44Z | 4 | success |
| [156313006616](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006616) | 2026-12-20T18:45:47Z | 4 | success |
| [156313006835](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006835) | 2026-12-20T18:59:50Z | 4 | success |
| [156371935258](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156371935258) | 2026-12-20T20:43:50Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156307576470](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576470) | 2026-12-20T17:24:18Z | 5 | success |
| [156307576745](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576745) | 2026-12-20T18:56:28Z | 6 | failure |
| [156395413139](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156395413139) | 2026-12-20T22:10:32Z | 5 | success |
| [156410756443](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156410756443) | 2026-12-20T22:48:18Z | 6 | success |
| [156533341319](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156533341319) | 2026-12-21T04:35:33Z | 6 | success |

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
| [156307576213](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576213) | 2026-12-20T17:37:26Z | 21 | success |
| [156307576829](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576829) | 2026-12-20T18:11:49Z | 21 | failure |
| [156313006552](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006552) | 2026-12-20T18:44:06Z | 21 | success |
| [156313006901](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006901) | 2026-12-20T20:29:43Z | 21 | cancelled |
| [156462891793](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156462891793) | 2026-12-21T01:41:14Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156307576025](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576025) | 2026-12-20T17:23:38Z | 12 | success |
| [156307576783](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576783) | 2026-12-20T17:56:48Z | 12 | failure |
| [156313005932](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313005932) | 2026-12-20T18:00:48Z | 12 | success |
| [156313006113](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006113) | 2026-12-20T19:03:45Z | 13 | failure |
| [156371935701](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156371935701) | 2026-12-20T21:40:27Z | 12 | cancelled |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155887586838](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586838) | 2026-12-19T20:18:51Z | 12 | failure |
| [155985881943](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155985881943) | 2026-12-19T23:53:21Z | 12 | failure |
| [156164149177](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164149177) | 2026-12-20T11:28:45Z | 12 | failure |
| [156307576224](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576224) | 2026-12-20T19:08:22Z | 12 | success |
| [156371935498](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156371935498) | 2026-12-20T21:36:43Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156307577313](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307577313) | 2026-12-20T18:20:22Z | 10 | failure |
| [156313006527](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006527) | 2026-12-20T18:54:00Z | 12 | failure |
| [156371935161](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156371935161) | 2026-12-20T21:10:58Z | 11 | failure |
| [156395413499](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156395413499) | 2026-12-20T22:28:02Z | 11 | cancelled |
| [156462890579](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156462890579) | 2026-12-21T01:15:41Z | 11 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155899300661](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899300661) | 2026-12-19T20:50:31Z | 11 | failure |
| [156164148505](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164148505) | 2026-12-20T11:08:12Z | 11 | failure |
| [156307576196](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576196) | 2026-12-20T18:32:54Z | 11 | failure |
| [156313006704](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006704) | 2026-12-20T18:37:01Z | 12 | success |
| [156313006682](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006682) | 2026-12-20T19:42:39Z | 12 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156307576151](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576151) | 2026-12-20T17:34:04Z | 10 | success |
| [156313006437](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006437) | 2026-12-20T18:44:38Z | 11 | failure |
| [156313006889](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156313006889) | 2026-12-20T20:29:09Z | 11 | cancelled |
| [156371935052](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156371935052) | 2026-12-20T20:57:52Z | 10 | success |
| [156462890009](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156462890009) | 2026-12-21T01:39:38Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155899300973](https://github.com/ROCm/TheRock/actions/runs/50514777526/job/155899300973) | 2026-12-19T19:31:55Z | 13 | failure |
| [156307576178](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576178) | 2026-12-20T18:57:44Z | 12 | success |
| [156371935719](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156371935719) | 2026-12-20T21:40:33Z | 12 | cancelled |
| [156462891712](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156462891712) | 2026-12-21T02:08:50Z | 13 | failure |
| [156533340704](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156533340704) | 2026-12-21T04:54:06Z | 16 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [156164148877](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156164148877) | 2026-12-20T12:50:38Z | 20 | failure |
| [156307576158](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576158) | 2026-12-20T17:37:44Z | 19 | success |
| [156307577275](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307577275) | 2026-12-20T18:58:32Z | 19 | failure |
| [156462891909](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156462891909) | 2026-12-21T03:10:58Z | 19 | failure |
| [156533340307](https://github.com/ROCm/TheRock/actions/runs/50594543217/job/156533340307) | 2026-12-21T04:56:09Z | 19 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [155887586225](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155887586225) | 2026-12-19T20:11:26Z | 16 | failure |
| [155985882143](https://github.com/ROCm/TheRock/actions/runs/50508336426/job/155985882143) | 2026-12-20T01:24:14Z | 17 | failure |
| [156307576400](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576400) | 2026-12-20T17:24:59Z | 19 | success |
| [156307576664](https://github.com/ROCm/TheRock/actions/runs/50647448517/job/156307576664) | 2026-12-20T19:29:12Z | 17 | failure |
| [156395413187](https://github.com/ROCm/TheRock/actions/runs/50641254138/job/156395413187) | 2026-12-20T22:18:23Z | 17 | failure |

</details>

[Run 118](https://github.com/auppari81/slow-machine-detector/actions/runs/50742938365) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
