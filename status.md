# Slow test machine status

Generated 2026-12-15T01:40:50Z

**11 flagged** · 7 clear · 7 stale · 1 with insufficient data

**595 distinct checks in 48 h.** Latest completion 2026-12-14T23:06:09Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 28 | 2 | 0 | 2026-12-14T21:12:30Z |
| wshctr-halobox-b48-05 | Flagged | open | 14 | 11 | 3 | 2026-12-14T23:06:09Z |
| wshsh11 | Flagged | open | 16 | 20 | 2 | 2026-12-14T19:42:50Z |
| wshsh14 | Flagged | open | 16 | 12 | 2 | 2026-12-14T22:18:12Z |
| wshsh15 | Flagged | open | 15 | 7 | 1 | 2026-12-14T21:52:18Z |
| wshsh16 | Flagged | open | 18 | 12 | 3 | 2026-12-14T21:19:33Z |
| wshsh2 | Flagged | open | 17 | 10 | 2 | 2026-12-14T19:17:37Z |
| wshsh3 | Flagged | open | 21 | 11 | 2 | 2026-12-14T21:10:08Z |
| wshsh4 | Flagged | open | 19 | 10 | 2 | 2026-12-14T21:16:52Z |
| wshsh5 | Flagged | open | 13 | 12 | 2 | 2026-12-14T22:22:19Z |
| wshsh6 | Flagged | open | 9 | 18 | 4 | 2026-12-14T21:16:00Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshsh8 | Insufficient data | open | 1 | 17 | 2 | 2026-12-14T20:56:48Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 52 | 0 | 0 | 2026-12-14T21:17:10Z |
| CS-ROC-DT043 | Clear | — | 64 | 1 | 0 | 2026-12-14T21:07:43Z |
| CS-RORDMZ-DT218 | Clear | — | 56 | 0 | 0 | 2026-12-14T21:29:50Z |
| CS-RORDMZ-DT238 | Clear | — | 55 | 1 | 0 | 2026-12-14T21:09:45Z |
| CS-RORDMZ-DT240 | Clear | — | 64 | 0 | 1 | 2026-12-14T21:16:12Z |
| CS-RORDMZ-DT242 | Clear | — | 50 | 0 | 0 | 2026-12-14T20:41:32Z |
| CS-RORDMZ-DT244 | Clear | — | 67 | 0 | 0 | 2026-12-14T21:07:32Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151902798500](https://github.com/ROCm/TheRock/actions/runs/49341009448/job/151902798500) | 2026-12-14T18:56:49Z | 2 | success |
| [151902799689](https://github.com/ROCm/TheRock/actions/runs/49341009448/job/151902799689) | 2026-12-14T19:17:39Z | 2 | success |
| [151972989548](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972989548) | 2026-12-14T20:35:08Z | 2 | success |
| [151972990211](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972990211) | 2026-12-14T20:55:57Z | 3 | success |
| [151972990597](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972990597) | 2026-12-14T21:12:30Z | 2 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151780431543](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151780431543) | 2026-12-14T16:17:33Z | 11 | failure |
| [151861714381](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714381) | 2026-12-14T17:42:34Z | 12 | success |
| [151861714473](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714473) | 2026-12-14T17:46:02Z | 11 | success |
| [151861715353](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861715353) | 2026-12-14T19:08:46Z | 11 | failure |
| [151972990065](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972990065) | 2026-12-14T23:06:09Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151727174167](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151727174167) | 2026-12-14T14:57:08Z | 21 | cancelled |
| [151861714359](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714359) | 2026-12-14T17:48:33Z | 20 | success |
| [151861714757](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714757) | 2026-12-14T18:52:39Z | 20 | failure |
| [151902798881](https://github.com/ROCm/TheRock/actions/runs/49341009448/job/151902798881) | 2026-12-14T19:08:38Z | 20 | success |
| [151902799918](https://github.com/ROCm/TheRock/actions/runs/49341009448/job/151902799918) | 2026-12-14T19:42:50Z | 20 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151861714816](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714816) | 2026-12-14T18:10:29Z | 12 | failure |
| [151861715361](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861715361) | 2026-12-14T18:14:08Z | 12 | success |
| [151861716091](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861716091) | 2026-12-14T19:55:38Z | 12 | cancelled |
| [151948589768](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151948589768) | 2026-12-14T19:59:22Z | 13 | success |
| [151972989151](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972989151) | 2026-12-14T22:18:12Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151749142814](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151749142814) | 2026-12-14T15:27:42Z | 7 | success |
| [151825170207](https://github.com/ROCm/TheRock/actions/runs/49323354485/job/151825170207) | 2026-12-14T17:42:56Z | 7 | success |
| [151861714705](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714705) | 2026-12-14T17:46:45Z | 7 | success |
| [151972990253](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972990253) | 2026-12-14T20:49:28Z | 7 | success |
| [151972990454](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972990454) | 2026-12-14T21:52:18Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151861714962](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714962) | 2026-12-14T18:15:30Z | 12 | failure |
| [151861716047](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861716047) | 2026-12-14T18:19:13Z | 12 | success |
| [151902797800](https://github.com/ROCm/TheRock/actions/runs/49341009448/job/151902797800) | 2026-12-14T18:43:11Z | 12 | success |
| [151902797926](https://github.com/ROCm/TheRock/actions/runs/49341009448/job/151902797926) | 2026-12-14T20:46:13Z | 12 | failure |
| [151972990502](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972990502) | 2026-12-14T21:19:33Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151587820985](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587820985) | 2026-12-14T12:39:29Z | 10 | failure |
| [151749140639](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151749140639) | 2026-12-14T15:41:21Z | 11 | failure |
| [151825170238](https://github.com/ROCm/TheRock/actions/runs/49323354485/job/151825170238) | 2026-12-14T18:38:11Z | 10 | success |
| [151902798659](https://github.com/ROCm/TheRock/actions/runs/49341009448/job/151902798659) | 2026-12-14T18:52:01Z | 10 | success |
| [151902798672](https://github.com/ROCm/TheRock/actions/runs/49341009448/job/151902798672) | 2026-12-14T19:17:37Z | 10 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151861714192](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714192) | 2026-12-14T18:21:33Z | 11 | success |
| [151861716725](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861716725) | 2026-12-14T18:54:44Z | 11 | failure |
| [151902798892](https://github.com/ROCm/TheRock/actions/runs/49341009448/job/151902798892) | 2026-12-14T19:03:58Z | 11 | success |
| [151902798312](https://github.com/ROCm/TheRock/actions/runs/49341009448/job/151902798312) | 2026-12-14T21:06:49Z | 11 | failure |
| [151972990425](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972990425) | 2026-12-14T21:10:08Z | 10 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151902798551](https://github.com/ROCm/TheRock/actions/runs/49341009448/job/151902798551) | 2026-12-14T18:46:39Z | 11 | success |
| [151902798451](https://github.com/ROCm/TheRock/actions/runs/49341009448/job/151902798451) | 2026-12-14T19:19:31Z | 10 | failure |
| [151972989565](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972989565) | 2026-12-14T20:18:49Z | 10 | success |
| [151972989355](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972989355) | 2026-12-14T20:39:22Z | 10 | success |
| [151972989847](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972989847) | 2026-12-14T21:16:52Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151574473274](https://github.com/ROCm/TheRock/actions/runs/49252490906/job/151574473274) | 2026-12-14T11:17:37Z | 11 | success |
| [151587818748](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587818748) | 2026-12-14T11:45:54Z | 12 | success |
| [151587819528](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587819528) | 2026-12-14T12:18:56Z | 11 | failure |
| [151861714562](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714562) | 2026-12-14T17:43:08Z | 12 | success |
| [151972989673](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972989673) | 2026-12-14T22:22:19Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151206676782](https://github.com/ROCm/TheRock/actions/runs/49142134558/job/151206676782) | 2026-12-13T21:41:36Z | 18 | failure |
| [151339680297](https://github.com/ROCm/TheRock/actions/runs/49142134558/job/151339680297) | 2026-12-14T04:05:44Z | 18 | failure |
| [151387040048](https://github.com/ROCm/TheRock/actions/runs/49143259937/job/151387040048) | 2026-12-14T04:41:34Z | 18 | failure |
| [151861714411](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714411) | 2026-12-14T17:46:56Z | 19 | success |
| [151972990350](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972990350) | 2026-12-14T21:16:00Z | 19 | failure |

</details>

[Run 23](https://github.com/auppari81/slow-machine-detector/actions/runs/49439948094) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
