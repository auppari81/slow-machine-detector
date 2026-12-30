# Slow test machine status

Generated 2026-12-30T18:59:35Z

**13 flagged** · 7 clear · 8 stale · 0 with insufficient data

**987 distinct checks in 48 h.** Latest completion 2026-12-30T17:23:49Z. This poll removed 0 repeated job IDs and 110 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 47 | 5 | 0 | 2026-12-30T16:36:28Z |
| wshctr-halobox-b48-05 | Flagged | open | 25 | 11 | 3 | 2026-12-30T17:03:04Z |
| wshsh1 | Flagged | open | 79 | 7 | 0 | 2026-12-30T16:43:02Z |
| wshsh11 | Flagged | open | 29 | 22 | 4 | 2026-12-30T17:04:56Z |
| wshsh14 | Flagged | open | 31 | 13 | 2 | 2026-12-30T16:39:17Z |
| wshsh15 | Flagged | open | 29 | 8 | 2 | 2026-12-30T16:34:38Z |
| wshsh16 | Flagged | open | 26 | 13 | 2 | 2026-12-30T16:34:11Z |
| wshsh2 | Flagged | open | 27 | 11 | 3 | 2026-12-30T16:31:26Z |
| wshsh3 | Flagged | open | 44 | 3 | 1 | 2026-12-30T17:23:49Z |
| wshsh4 | Flagged | open | 26 | 11 | 2 | 2026-12-30T16:52:26Z |
| wshsh5 | Flagged | open | 32 | 13 | 3 | 2026-12-30T17:04:47Z |
| wshsh6 | Flagged | open | 23 | 20 | 1 | 2026-12-30T16:34:26Z |
| wshsh8 | Flagged | open | 20 | 18 | 1 | 2026-12-30T16:30:45Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshctr-halobox-b13-01 | Stale | open | 0 | 5 | 1 | 2026-12-26T10:47:09Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 80 | 1 | 0 | 2026-12-30T16:30:31Z |
| CS-ROC-DT043 | Clear | — | 75 | 0 | 0 | 2026-12-30T16:28:42Z |
| CS-RORDMZ-DT218 | Clear | — | 84 | 0 | 0 | 2026-12-30T16:28:42Z |
| CS-RORDMZ-DT238 | Clear | — | 76 | 1 | 0 | 2026-12-30T16:33:24Z |
| CS-RORDMZ-DT240 | Clear | — | 83 | 0 | 0 | 2026-12-30T16:51:53Z |
| CS-RORDMZ-DT242 | Clear | — | 69 | 1 | 0 | 2026-12-30T16:37:13Z |
| CS-RORDMZ-DT244 | Clear | — | 82 | 0 | 0 | 2026-12-30T16:26:30Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163245011780](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245011780) | 2026-12-30T12:32:43Z | 5 | success |
| [163331321637](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163331321637) | 2026-12-30T14:41:46Z | 4 | success |
| [163382538870](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163382538870) | 2026-12-30T16:00:58Z | 5 | success |
| [163389371368](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389371368) | 2026-12-30T16:13:12Z | 5 | success |
| [163389372446](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372446) | 2026-12-30T16:36:28Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163103621914](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621914) | 2026-12-30T08:18:50Z | 11 | cancelled |
| [163131684398](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163131684398) | 2026-12-30T09:23:32Z | 12 | failure |
| [163245010112](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245010112) | 2026-12-30T12:26:27Z | 11 | failure |
| [163245011445](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245011445) | 2026-12-30T12:53:30Z | 11 | success |
| [163389371067](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389371067) | 2026-12-30T17:03:04Z | 11 | failure |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163331321253](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163331321253) | 2026-12-30T14:46:28Z | 10 | success |
| [163389370682](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389370682) | 2026-12-30T16:12:19Z | 6 | success |
| [163389372008](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372008) | 2026-12-30T16:19:41Z | 7 | success |
| [163389372471](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372471) | 2026-12-30T16:22:59Z | 6 | success |
| [163389372793](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372793) | 2026-12-30T16:43:02Z | 7 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163005267266](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163005267266) | 2026-12-30T04:21:53Z | 21 | failure |
| [163035665958](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163035665958) | 2026-12-30T05:49:47Z | 21 | failure |
| [163103621189](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621189) | 2026-12-30T08:04:39Z | 22 | success |
| [163245010948](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245010948) | 2026-12-30T13:57:18Z | 22 | failure |
| [163389369835](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389369835) | 2026-12-30T17:04:56Z | 22 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163206506835](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163206506835) | 2026-12-30T11:14:23Z | 13 | failure |
| [163245010122](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245010122) | 2026-12-30T12:55:59Z | 12 | failure |
| [163389369823](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389369823) | 2026-12-30T16:05:22Z | 13 | success |
| [163389372176](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372176) | 2026-12-30T16:18:24Z | 12 | success |
| [163389372814](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372814) | 2026-12-30T16:39:17Z | 13 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163103622601](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103622601) | 2026-12-30T07:58:23Z | 8 | success |
| [163131683837](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163131683837) | 2026-12-30T08:52:40Z | 8 | failure |
| [163245009376](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245009376) | 2026-12-30T12:18:31Z | 8 | success |
| [163245011638](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245011638) | 2026-12-30T12:32:18Z | 8 | success |
| [163389370608](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389370608) | 2026-12-30T16:34:38Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163103621134](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621134) | 2026-12-30T07:46:11Z | 17 | success |
| [163103622319](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103622319) | 2026-12-30T07:54:47Z | 12 | success |
| [163245010257](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245010257) | 2026-12-30T12:02:22Z | 13 | success |
| [163245011179](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245011179) | 2026-12-30T14:05:34Z | 13 | failure |
| [163389370619](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389370619) | 2026-12-30T16:34:11Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162852649044](https://github.com/ROCm/TheRock/actions/runs/52614993680/job/162852649044) | 2026-12-30T00:58:40Z | 11 | success |
| [163089598445](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163089598445) | 2026-12-30T07:33:35Z | 11 | failure |
| [163103621819](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621819) | 2026-12-30T08:07:09Z | 11 | failure |
| [163245010999](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245010999) | 2026-12-30T13:55:59Z | 11 | failure |
| [163389369759](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389369759) | 2026-12-30T16:31:26Z | 11 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163275551086](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163275551086) | 2026-12-30T13:30:04Z | 4 | success |
| [163331321594](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163331321594) | 2026-12-30T14:54:08Z | 4 | success |
| [163389369893](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389369893) | 2026-12-30T16:10:20Z | 3 | success |
| [163389372236](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372236) | 2026-12-30T16:18:04Z | 3 | success |
| [163389372648](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372648) | 2026-12-30T17:23:49Z | 3 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163245011159](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245011159) | 2026-12-30T12:02:00Z | 11 | success |
| [163245011161](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245011161) | 2026-12-30T14:04:31Z | 11 | failure |
| [163389369174](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389369174) | 2026-12-30T16:05:43Z | 10 | success |
| [163389372362](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372362) | 2026-12-30T16:19:16Z | 10 | success |
| [163389372924](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372924) | 2026-12-30T16:52:26Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163103621240](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621240) | 2026-12-30T08:19:06Z | 13 | cancelled |
| [163206506698](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163206506698) | 2026-12-30T11:44:27Z | 13 | failure |
| [163245010415](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245010415) | 2026-12-30T11:57:28Z | 13 | success |
| [163245011262](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245011262) | 2026-12-30T13:00:33Z | 13 | failure |
| [163389371128](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389371128) | 2026-12-30T17:04:47Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163103622238](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103622238) | 2026-12-30T07:50:59Z | 22 | success |
| [163245010667](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245010667) | 2026-12-30T12:20:26Z | 20 | success |
| [163245011817](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245011817) | 2026-12-30T14:24:19Z | 20 | cancelled |
| [163331321422](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163331321422) | 2026-12-30T15:02:06Z | 20 | failure |
| [163389370726](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389370726) | 2026-12-30T16:34:26Z | 21 | success |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163103621331](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621331) | 2026-12-30T07:54:04Z | 18 | failure |
| [163128451666](https://github.com/ROCm/TheRock/actions/runs/52700096097/job/163128451666) | 2026-12-30T08:17:04Z | 17 | success |
| [163245010247](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245010247) | 2026-12-30T12:06:14Z | 19 | success |
| [163245011155](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245011155) | 2026-12-30T12:42:37Z | 17 | success |
| [163389370651](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389370651) | 2026-12-30T16:30:45Z | 18 | success |

</details>

[Run 263](https://github.com/auppari81/slow-machine-detector/actions/runs/52817252569) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
