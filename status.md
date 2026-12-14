# Slow test machine status

Generated 2026-12-14T21:43:35Z

**11 flagged** · 7 clear · 8 stale · 0 with insufficient data

**488 distinct checks in 48 h.** Latest completion 2026-12-14T19:55:38Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 22 | 2 | 0 | 2026-12-14T18:21:17Z |
| wshctr-halobox-b48-05 | Flagged | open | 13 | 11 | 3 | 2026-12-14T19:08:46Z |
| wshsh11 | Flagged | open | 14 | 20 | 3 | 2026-12-14T18:52:39Z |
| wshsh14 | Flagged | open | 15 | 12 | 2 | 2026-12-14T19:55:38Z |
| wshsh15 | Flagged | open | 13 | 7 | 1 | 2026-12-14T17:46:45Z |
| wshsh16 | Flagged | open | 16 | 12 | 3 | 2026-12-14T18:19:13Z |
| wshsh2 | Flagged | open | 16 | 10 | 3 | 2026-12-14T18:38:11Z |
| wshsh3 | Flagged | open | 18 | 11 | 2 | 2026-12-14T18:54:44Z |
| wshsh4 | Flagged | open | 14 | 10 | 1 | 2026-12-14T18:43:55Z |
| wshsh5 | Flagged | open | 12 | 11 | 2 | 2026-12-14T17:43:08Z |
| wshsh6 | Flagged | open | 9 | 18 | 3 | 2026-12-14T17:46:56Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshsh8 | Stale | open | 0 | 16 | 2 | 2026-12-12T21:24:24Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 42 | 0 | 0 | 2026-12-14T18:25:52Z |
| CS-ROC-DT043 | Clear | — | 49 | 0 | 0 | 2026-12-14T18:25:58Z |
| CS-RORDMZ-DT218 | Clear | — | 43 | 0 | 0 | 2026-12-14T18:23:53Z |
| CS-RORDMZ-DT238 | Clear | — | 47 | 1 | 0 | 2026-12-14T18:22:37Z |
| CS-RORDMZ-DT240 | Clear | — | 52 | 0 | 0 | 2026-12-14T18:28:45Z |
| CS-RORDMZ-DT242 | Clear | — | 43 | 0 | 0 | 2026-12-14T18:24:29Z |
| CS-RORDMZ-DT244 | Clear | — | 50 | 1 | 0 | 2026-12-14T18:26:07Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151587820454](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587820454) | 2026-12-14T12:09:14Z | 2 | success |
| [151587821011](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587821011) | 2026-12-14T12:30:12Z | 3 | success |
| [151819555617](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151819555617) | 2026-12-14T16:44:33Z | 2 | success |
| [151861713418](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861713418) | 2026-12-14T17:31:40Z | 2 | success |
| [151861714930](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714930) | 2026-12-14T18:21:17Z | 2 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151416091791](https://github.com/ROCm/TheRock/actions/runs/49143259937/job/151416091791) | 2026-12-14T05:56:19Z | 11 | failure |
| [151780431543](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151780431543) | 2026-12-14T16:17:33Z | 11 | failure |
| [151861714381](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714381) | 2026-12-14T17:42:34Z | 12 | success |
| [151861714473](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714473) | 2026-12-14T17:46:02Z | 11 | success |
| [151861715353](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861715353) | 2026-12-14T19:08:46Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151587819469](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587819469) | 2026-12-14T12:49:16Z | 20 | failure |
| [151688749723](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151688749723) | 2026-12-14T14:16:18Z | 20 | failure |
| [151727174167](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151727174167) | 2026-12-14T14:57:08Z | 21 | cancelled |
| [151861714359](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714359) | 2026-12-14T17:48:33Z | 20 | success |
| [151861714757](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714757) | 2026-12-14T18:52:39Z | 20 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151688750573](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151688750573) | 2026-12-14T14:15:12Z | 12 | failure |
| [151861714330](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714330) | 2026-12-14T17:37:12Z | 12 | success |
| [151861714816](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714816) | 2026-12-14T18:10:29Z | 12 | failure |
| [151861715361](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861715361) | 2026-12-14T18:14:08Z | 12 | success |
| [151861716091](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861716091) | 2026-12-14T19:55:38Z | 12 | cancelled |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151587820510](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587820510) | 2026-12-14T12:17:30Z | 7 | success |
| [151587819163](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587819163) | 2026-12-14T12:50:41Z | 7 | failure |
| [151749142814](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151749142814) | 2026-12-14T15:27:42Z | 7 | success |
| [151825170207](https://github.com/ROCm/TheRock/actions/runs/49323354485/job/151825170207) | 2026-12-14T17:42:56Z | 7 | success |
| [151861714705](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714705) | 2026-12-14T17:46:45Z | 7 | success |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151688749535](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151688749535) | 2026-12-14T14:19:29Z | 12 | failure |
| [151749141622](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151749141622) | 2026-12-14T17:08:31Z | 12 | failure |
| [151861714453](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714453) | 2026-12-14T17:42:01Z | 11 | success |
| [151861714962](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714962) | 2026-12-14T18:15:30Z | 12 | failure |
| [151861716047](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861716047) | 2026-12-14T18:19:13Z | 12 | success |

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
| [151744148157](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151744148157) | 2026-12-14T15:33:04Z | 11 | failure |
| [151849234140](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151849234140) | 2026-12-14T17:32:51Z | 11 | cancelled |
| [151861713962](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861713962) | 2026-12-14T17:57:40Z | 11 | success |
| [151861714192](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714192) | 2026-12-14T18:21:33Z | 11 | success |
| [151861716725](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861716725) | 2026-12-14T18:54:44Z | 11 | failure |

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
| [151339679893](https://github.com/ROCm/TheRock/actions/runs/49142134558/job/151339679893) | 2026-12-14T03:05:24Z | 11 | failure |
| [151574473274](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151574473274) | 2026-12-14T11:17:37Z | 11 | success |
| [151587818748](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587818748) | 2026-12-14T11:45:54Z | 12 | success |
| [151587819528](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587819528) | 2026-12-14T12:18:56Z | 11 | failure |
| [151861714562](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714562) | 2026-12-14T17:43:08Z | 12 | success |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151206676508](https://github.com/ROCm/TheRock/actions/runs/49142134558/job/151206676508) | 2026-12-13T19:37:23Z | 18 | success |
| [151206676782](https://github.com/ROCm/TheRock/actions/runs/49142134558/job/151206676782) | 2026-12-13T21:41:36Z | 18 | failure |
| [151339680297](https://github.com/ROCm/TheRock/actions/runs/49142134558/job/151339680297) | 2026-12-14T04:05:44Z | 18 | failure |
| [151387040048](https://github.com/ROCm/TheRock/actions/runs/49143259937/job/151387040048) | 2026-12-14T04:41:34Z | 18 | failure |
| [151861714411](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714411) | 2026-12-14T17:46:56Z | 19 | success |

</details>

[Run 21](https://github.com/auppari81/slow-machine-detector/actions/runs/49399192075) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
