# Slow test machine status

Generated 2026-12-14T19:59:02Z

**12 flagged** · 7 clear · 7 stale · 0 with insufficient data

**476 distinct checks in 48 h.** Latest completion 2026-12-14T18:43:55Z. This poll removed 60 repeated job IDs and 230 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 22 | 3 | 0 | 2026-12-14T16:44:33Z |
| wshctr-halobox-b48-05 | Flagged | open | 15 | 11 | 5 | 2026-12-14T16:17:33Z |
| wshsh11 | Flagged | open | 13 | 20 | 2 | 2026-12-14T14:57:08Z |
| wshsh14 | Flagged | open | 13 | 12 | 3 | 2026-12-14T14:15:12Z |
| wshsh15 | Flagged | open | 14 | 7 | 2 | 2026-12-14T17:42:56Z |
| wshsh16 | Flagged | open | 14 | 12 | 4 | 2026-12-14T17:08:31Z |
| wshsh2 | Flagged | open | 16 | 10 | 3 | 2026-12-14T18:38:11Z |
| wshsh3 | Flagged | open | 16 | 11 | 3 | 2026-12-14T17:32:51Z |
| wshsh4 | Flagged | open | 16 | 10 | 1 | 2026-12-14T18:43:55Z |
| wshsh5 | Flagged | open | 13 | 11 | 3 | 2026-12-14T12:18:56Z |
| wshsh6 | Flagged | open | 8 | 18 | 4 | 2026-12-14T04:41:34Z |
| wshsh8 | Flagged | open | 2 | 16 | 2 | 2026-12-12T21:24:24Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 43 | 1 | 0 | 2026-12-14T16:46:35Z |
| CS-ROC-DT043 | Clear | — | 46 | 1 | 0 | 2026-12-14T12:28:31Z |
| CS-RORDMZ-DT218 | Clear | — | 42 | 0 | 0 | 2026-12-14T16:48:11Z |
| CS-RORDMZ-DT238 | Clear | — | 45 | 0 | 0 | 2026-12-14T18:10:06Z |
| CS-RORDMZ-DT240 | Clear | — | 48 | 0 | 1 | 2026-12-14T16:48:59Z |
| CS-RORDMZ-DT242 | Clear | — | 43 | 0 | 0 | 2026-12-14T13:59:21Z |
| CS-RORDMZ-DT244 | Clear | — | 47 | 0 | 0 | 2026-12-14T17:23:20Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151574472962](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151574472962) | 2026-12-14T11:38:37Z | 3 | success |
| [151574474198](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151574474198) | 2026-12-14T11:58:31Z | 3 | success |
| [151587820454](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587820454) | 2026-12-14T12:09:14Z | 2 | success |
| [151587821011](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587821011) | 2026-12-14T12:30:12Z | 3 | success |
| [151819555617](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151819555617) | 2026-12-14T16:44:33Z | 2 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151339375929](https://github.com/ROCm/TheRock/actions/runs/49143259937/job/151339375929) | 2026-12-14T02:35:49Z | 11 | failure |
| [151387039442](https://github.com/ROCm/TheRock/actions/runs/49143259937/job/151387039442) | 2026-12-14T04:39:32Z | 11 | failure |
| [151402144572](https://github.com/ROCm/TheRock/actions/runs/49143259937/job/151402144572) | 2026-12-14T05:20:20Z | 11 | failure |
| [151416091791](https://github.com/ROCm/TheRock/actions/runs/49143259937/job/151416091791) | 2026-12-14T05:56:19Z | 11 | failure |
| [151780431543](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151780431543) | 2026-12-14T16:17:33Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151587819877](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587819877) | 2026-12-14T12:01:36Z | 21 | success |
| [151587820565](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587820565) | 2026-12-14T12:14:52Z | 20 | success |
| [151587819469](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587819469) | 2026-12-14T12:49:16Z | 20 | failure |
| [151688749723](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151688749723) | 2026-12-14T14:16:18Z | 20 | failure |
| [151727174167](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151727174167) | 2026-12-14T14:57:08Z | 21 | cancelled |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151210899511](https://github.com/ROCm/TheRock/actions/runs/49143259937/job/151210899511) | 2026-12-13T20:53:35Z | 12 | success |
| [151339679733](https://github.com/ROCm/TheRock/actions/runs/49142134558/job/151339679733) | 2026-12-14T02:24:12Z | 12 | success |
| [151387814911](https://github.com/ROCm/TheRock/actions/runs/49142134558/job/151387814911) | 2026-12-14T05:12:42Z | 12 | failure |
| [151574473944](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151574473944) | 2026-12-14T13:35:55Z | 12 | failure |
| [151688750573](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151688750573) | 2026-12-14T14:15:12Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151574474239](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151574474239) | 2026-12-14T12:14:07Z | 7 | failure |
| [151587820510](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587820510) | 2026-12-14T12:17:30Z | 7 | success |
| [151587819163](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587819163) | 2026-12-14T12:50:41Z | 7 | failure |
| [151749142814](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151749142814) | 2026-12-14T15:27:42Z | 7 | success |
| [151825170207](https://github.com/ROCm/TheRock/actions/runs/49323354485/job/151825170207) | 2026-12-14T17:42:56Z | 7 | success |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151574473348](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151574473348) | 2026-12-14T11:43:55Z | 12 | failure |
| [151574473969](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151574473969) | 2026-12-14T11:53:40Z | 12 | success |
| [151587820102](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587820102) | 2026-12-14T12:57:00Z | 12 | failure |
| [151688749535](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151688749535) | 2026-12-14T14:19:29Z | 12 | failure |
| [151749141622](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151749141622) | 2026-12-14T17:08:31Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151387814695](https://github.com/ROCm/TheRock/actions/runs/49142134558/job/151387814695) | 2026-12-14T05:12:40Z | 10 | failure |
| [151587819162](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587819162) | 2026-12-14T12:05:54Z | 10 | success |
| [151587820985](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587820985) | 2026-12-14T12:39:29Z | 10 | failure |
| [151749140639](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151749140639) | 2026-12-14T15:41:21Z | 11 | failure |
| [151825170238](https://github.com/ROCm/TheRock/actions/runs/49323354485/job/151825170238) | 2026-12-14T18:38:11Z | 10 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151574473994](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151574473994) | 2026-12-14T11:51:21Z | 11 | success |
| [151587819664](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587819664) | 2026-12-14T12:54:18Z | 10 | failure |
| [151686431517](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151686431517) | 2026-12-14T14:16:08Z | 10 | failure |
| [151744148157](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151744148157) | 2026-12-14T15:33:04Z | 11 | failure |
| [151849234140](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151849234140) | 2026-12-14T17:32:51Z | 11 | cancelled |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151210898718](https://github.com/ROCm/TheRock/actions/runs/49143259937/job/151210898718) | 2026-12-13T20:34:39Z | 10 | success |
| [151210899216](https://github.com/ROCm/TheRock/actions/runs/49143259937/job/151210899216) | 2026-12-13T21:52:19Z | 10 | success |
| [151574473485](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151574473485) | 2026-12-14T12:41:49Z | 10 | success |
| [151686431352](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151686431352) | 2026-12-14T15:03:41Z | 10 | cancelled |
| [151825170317](https://github.com/ROCm/TheRock/actions/runs/49323354485/job/151825170317) | 2026-12-14T18:43:55Z | 10 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151210898909](https://github.com/ROCm/TheRock/actions/runs/49143259937/job/151210898909) | 2026-12-13T22:23:51Z | 11 | failure |
| [151339679893](https://github.com/ROCm/TheRock/actions/runs/49142134558/job/151339679893) | 2026-12-14T03:05:24Z | 11 | failure |
| [151574473274](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151574473274) | 2026-12-14T11:17:37Z | 11 | success |
| [151587818748](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587818748) | 2026-12-14T11:45:54Z | 12 | success |
| [151587819528](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587819528) | 2026-12-14T12:18:56Z | 11 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151014814904](https://github.com/ROCm/TheRock/actions/runs/49014068325/job/151014814904) | 2026-12-13T12:11:52Z | 18 | failure |
| [151206676508](https://github.com/ROCm/TheRock/actions/runs/49142134558/job/151206676508) | 2026-12-13T19:37:23Z | 18 | success |
| [151206676782](https://github.com/ROCm/TheRock/actions/runs/49142134558/job/151206676782) | 2026-12-13T21:41:36Z | 18 | failure |
| [151339680297](https://github.com/ROCm/TheRock/actions/runs/49142134558/job/151339680297) | 2026-12-14T04:05:44Z | 18 | failure |
| [151387040048](https://github.com/ROCm/TheRock/actions/runs/49143259937/job/151387040048) | 2026-12-14T04:41:34Z | 18 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [150724901065](https://github.com/ROCm/TheRock/actions/runs/48994951460/job/150724901065) | 2026-12-12T17:55:18Z | 16 | success |
| [150724901106](https://github.com/ROCm/TheRock/actions/runs/48994951460/job/150724901106) | 2026-12-12T18:03:22Z | 16 | success |
| [150724901429](https://github.com/ROCm/TheRock/actions/runs/48994951460/job/150724901429) | 2026-12-12T18:37:02Z | 18 | failure |
| [150793142619](https://github.com/ROCm/TheRock/actions/runs/49014068325/job/150793142619) | 2026-12-12T20:50:36Z | 17 | success |
| [150794310378](https://github.com/ROCm/TheRock/actions/runs/49014068325/job/150794310378) | 2026-12-12T21:24:24Z | 16 | failure |

</details>

[Run 20](https://github.com/auppari81/slow-machine-detector/actions/runs/49374881080) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
