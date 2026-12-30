# Slow test machine status

Generated 2026-12-30T20:53:10Z

**13 flagged** · 7 clear · 8 stale · 0 with insufficient data

**1,000 distinct checks in 48 h.** Latest completion 2026-12-30T19:23:05Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 46 | 5 | 0 | 2026-12-30T17:54:28Z |
| wshctr-halobox-b48-05 | Flagged | open | 25 | 11 | 4 | 2026-12-30T17:46:21Z |
| wshsh1 | Flagged | open | 77 | 6 | 0 | 2026-12-30T17:44:01Z |
| wshsh11 | Flagged | open | 27 | 22 | 4 | 2026-12-30T19:17:25Z |
| wshsh14 | Flagged | open | 32 | 13 | 0 | 2026-12-30T17:48:06Z |
| wshsh15 | Flagged | open | 31 | 8 | 2 | 2026-12-30T18:15:47Z |
| wshsh16 | Flagged | open | 28 | 13 | 3 | 2026-12-30T18:25:05Z |
| wshsh2 | Flagged | open | 28 | 11 | 2 | 2026-12-30T17:47:37Z |
| wshsh3 | Flagged | open | 43 | 3 | 2 | 2026-12-30T18:30:43Z |
| wshsh4 | Flagged | open | 28 | 11 | 2 | 2026-12-30T18:27:33Z |
| wshsh5 | Flagged | open | 31 | 13 | 4 | 2026-12-30T19:16:43Z |
| wshsh6 | Flagged | open | 25 | 21 | 1 | 2026-12-30T17:58:50Z |
| wshsh8 | Flagged | open | 21 | 18 | 1 | 2026-12-30T19:23:05Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshctr-halobox-b13-01 | Stale | open | 0 | 5 | 1 | 2026-12-26T10:47:09Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 83 | 0 | 0 | 2026-12-30T17:52:11Z |
| CS-ROC-DT043 | Clear | — | 77 | 0 | 1 | 2026-12-30T17:48:38Z |
| CS-RORDMZ-DT218 | Clear | — | 82 | 0 | 0 | 2026-12-30T17:51:42Z |
| CS-RORDMZ-DT238 | Clear | — | 79 | 0 | 0 | 2026-12-30T17:52:17Z |
| CS-RORDMZ-DT240 | Clear | — | 82 | 1 | 0 | 2026-12-30T17:46:15Z |
| CS-RORDMZ-DT242 | Clear | — | 71 | 1 | 0 | 2026-12-30T17:51:16Z |
| CS-RORDMZ-DT244 | Clear | — | 84 | 0 | 0 | 2026-12-30T17:51:03Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163382538870](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163382538870) | 2026-12-30T16:00:58Z | 5 | success |
| [163389371368](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389371368) | 2026-12-30T16:13:12Z | 5 | success |
| [163389372446](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372446) | 2026-12-30T16:36:28Z | 4 | success |
| [163434434345](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434345) | 2026-12-30T17:24:41Z | 7 | success |
| [163434435431](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435431) | 2026-12-30T17:54:28Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163131684398](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163131684398) | 2026-12-30T09:23:32Z | 12 | failure |
| [163245010112](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245010112) | 2026-12-30T12:26:27Z | 11 | failure |
| [163245011445](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245011445) | 2026-12-30T12:53:30Z | 11 | success |
| [163389371067](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389371067) | 2026-12-30T17:03:04Z | 11 | failure |
| [163434434265](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434265) | 2026-12-30T17:46:21Z | 12 | failure |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163389372471](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372471) | 2026-12-30T16:22:59Z | 6 | success |
| [163389372793](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372793) | 2026-12-30T16:43:02Z | 7 | success |
| [163434434216](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434216) | 2026-12-30T17:20:06Z | 6 | success |
| [163434434791](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434791) | 2026-12-30T17:37:59Z | 6 | success |
| [163434435888](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435888) | 2026-12-30T17:44:01Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163035665958](https://github.com/ROCm/TheRock/actions/runs/52562000357/job/163035665958) | 2026-12-30T05:49:47Z | 21 | failure |
| [163103621189](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621189) | 2026-12-30T08:04:39Z | 22 | success |
| [163245010948](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245010948) | 2026-12-30T13:57:18Z | 22 | failure |
| [163389369835](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389369835) | 2026-12-30T17:04:56Z | 22 | failure |
| [163434434575](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434575) | 2026-12-30T19:17:25Z | 22 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163389369823](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389369823) | 2026-12-30T16:05:22Z | 13 | success |
| [163389372176](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372176) | 2026-12-30T16:18:24Z | 12 | success |
| [163389372814](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372814) | 2026-12-30T16:39:17Z | 13 | success |
| [163434434382](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434382) | 2026-12-30T17:21:46Z | 14 | success |
| [163434435224](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435224) | 2026-12-30T17:48:06Z | 13 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163245011638](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245011638) | 2026-12-30T12:32:18Z | 8 | success |
| [163389370608](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389370608) | 2026-12-30T16:34:38Z | 8 | failure |
| [163434434335](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434335) | 2026-12-30T17:39:00Z | 7 | success |
| [163434436021](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434436021) | 2026-12-30T17:42:04Z | 8 | success |
| [163434436589](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434436589) | 2026-12-30T18:15:47Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163245011179](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245011179) | 2026-12-30T14:05:34Z | 13 | failure |
| [163389370619](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389370619) | 2026-12-30T16:34:11Z | 13 | failure |
| [163432218087](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163432218087) | 2026-12-30T17:13:15Z | 12 | success |
| [163434434384](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434384) | 2026-12-30T17:21:43Z | 13 | success |
| [163434435019](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435019) | 2026-12-30T18:25:05Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163103621819](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163103621819) | 2026-12-30T08:07:09Z | 11 | failure |
| [163245010999](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245010999) | 2026-12-30T13:55:59Z | 11 | failure |
| [163389369759](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389369759) | 2026-12-30T16:31:26Z | 11 | success |
| [163434433843](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434433843) | 2026-12-30T17:17:17Z | 11 | success |
| [163434435104](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435104) | 2026-12-30T17:47:37Z | 11 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163331321594](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163331321594) | 2026-12-30T14:54:08Z | 4 | success |
| [163389369893](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389369893) | 2026-12-30T16:10:20Z | 3 | success |
| [163389372236](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372236) | 2026-12-30T16:18:04Z | 3 | success |
| [163389372648](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372648) | 2026-12-30T17:23:49Z | 3 | failure |
| [163434435312](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435312) | 2026-12-30T18:30:43Z | 3 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163389372362](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372362) | 2026-12-30T16:19:16Z | 10 | success |
| [163389372924](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389372924) | 2026-12-30T16:52:26Z | 11 | failure |
| [163434434408](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434408) | 2026-12-30T17:21:27Z | 11 | success |
| [163434435520](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435520) | 2026-12-30T17:24:43Z | 11 | success |
| [163434435494](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435494) | 2026-12-30T18:27:33Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163206506698](https://github.com/ROCm/TheRock/actions/runs/52691261216/job/163206506698) | 2026-12-30T11:44:27Z | 13 | failure |
| [163245010415](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245010415) | 2026-12-30T11:57:28Z | 13 | success |
| [163245011262](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245011262) | 2026-12-30T13:00:33Z | 13 | failure |
| [163389371128](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389371128) | 2026-12-30T17:04:47Z | 12 | failure |
| [163434434525](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434525) | 2026-12-30T19:16:43Z | 13 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163331321422](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163331321422) | 2026-12-30T15:02:06Z | 20 | failure |
| [163389370726](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389370726) | 2026-12-30T16:34:26Z | 21 | success |
| [163434434332](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434332) | 2026-12-30T17:25:40Z | 21 | success |
| [163434435752](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434435752) | 2026-12-30T17:40:26Z | 20 | success |
| [163434436522](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434436522) | 2026-12-30T17:58:50Z | 21 | success |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163245010247](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245010247) | 2026-12-30T12:06:14Z | 19 | success |
| [163245011155](https://github.com/ROCm/TheRock/actions/runs/52733286387/job/163245011155) | 2026-12-30T12:42:37Z | 17 | success |
| [163389370651](https://github.com/ROCm/TheRock/actions/runs/52770725908/job/163389370651) | 2026-12-30T16:30:45Z | 18 | success |
| [163434433989](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434433989) | 2026-12-30T17:19:23Z | 17 | success |
| [163434434903](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163434434903) | 2026-12-30T19:23:05Z | 18 | failure |

</details>

[Run 265](https://github.com/auppari81/slow-machine-detector/actions/runs/52837607560) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
