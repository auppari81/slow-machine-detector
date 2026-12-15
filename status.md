# Slow test machine status

Generated 2026-12-15T03:55:05Z

**12 flagged** · 7 clear · 7 stale · 0 with insufficient data

**825 distinct checks in 48 h.** Latest completion 2026-12-15T02:10:29Z. This poll removed 0 repeated job IDs and 145 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 37 | 2 | 1 | 2026-12-15T00:25:20Z |
| wshctr-halobox-b48-05 | Flagged | open | 18 | 11 | 2 | 2026-12-15T00:53:43Z |
| wshsh11 | Flagged | open | 22 | 21 | 1 | 2026-12-15T02:01:38Z |
| wshsh14 | Flagged | open | 19 | 12 | 3 | 2026-12-15T02:05:37Z |
| wshsh15 | Flagged | open | 23 | 8 | 1 | 2026-12-15T00:45:01Z |
| wshsh16 | Flagged | open | 24 | 12 | 1 | 2026-12-14T22:58:22Z |
| wshsh2 | Flagged | open | 23 | 10 | 2 | 2026-12-15T02:02:59Z |
| wshsh3 | Flagged | open | 23 | 11 | 2 | 2026-12-15T01:11:01Z |
| wshsh4 | Flagged | open | 27 | 10 | 3 | 2026-12-15T00:38:01Z |
| wshsh5 | Flagged | open | 15 | 12 | 2 | 2026-12-14T23:05:16Z |
| wshsh6 | Flagged | open | 14 | 19 | 2 | 2026-12-14T22:49:45Z |
| wshsh8 | Flagged | open | 3 | 17 | 3 | 2026-12-15T00:52:11Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 80 | 1 | 0 | 2026-12-15T01:30:48Z |
| CS-ROC-DT043 | Clear | — | 81 | 1 | 1 | 2026-12-15T00:34:58Z |
| CS-RORDMZ-DT218 | Clear | — | 80 | 0 | 0 | 2026-12-15T02:10:29Z |
| CS-RORDMZ-DT238 | Clear | — | 76 | 1 | 0 | 2026-12-15T00:30:39Z |
| CS-RORDMZ-DT240 | Clear | — | 90 | 1 | 0 | 2026-12-15T00:37:15Z |
| CS-RORDMZ-DT242 | Clear | — | 76 | 0 | 0 | 2026-12-15T00:19:43Z |
| CS-RORDMZ-DT244 | Clear | — | 94 | 0 | 0 | 2026-12-15T00:19:23Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152024081675](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024081675) | 2026-12-14T21:59:17Z | 2 | success |
| [152024474108](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024474108) | 2026-12-14T22:51:42Z | 2 | success |
| [152116842924](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116842924) | 2026-12-14T23:36:39Z | 2 | success |
| [152116843032](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116843032) | 2026-12-15T00:14:01Z | 2 | failure |
| [152116843458](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116843458) | 2026-12-15T00:25:20Z | 2 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151945309376](https://github.com/ROCm/TheRock/actions/runs/49350253174/job/151945309376) | 2026-12-14T19:48:16Z | 12 | success |
| [151945311733](https://github.com/ROCm/TheRock/actions/runs/49350253174/job/151945311733) | 2026-12-14T20:01:31Z | 11 | success |
| [151945312112](https://github.com/ROCm/TheRock/actions/runs/49350253174/job/151945312112) | 2026-12-14T21:03:42Z | 11 | failure |
| [151972990065](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972990065) | 2026-12-14T23:06:09Z | 11 | failure |
| [152116842896](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116842896) | 2026-12-15T00:53:43Z | 11 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152024473967](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024473967) | 2026-12-14T22:24:14Z | 21 | success |
| [152024474649](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024474649) | 2026-12-14T22:31:07Z | 21 | success |
| [152024475092](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024475092) | 2026-12-14T22:50:23Z | 21 | success |
| [152116843399](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116843399) | 2026-12-14T23:57:33Z | 21 | success |
| [152116844383](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116844383) | 2026-12-15T02:01:38Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151948589768](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151948589768) | 2026-12-14T19:59:22Z | 13 | success |
| [151972989151](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972989151) | 2026-12-14T22:18:12Z | 12 | failure |
| [152024082648](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024082648) | 2026-12-14T22:51:24Z | 12 | failure |
| [152116843401](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116843401) | 2026-12-14T23:47:52Z | 12 | success |
| [152116844164](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116844164) | 2026-12-15T02:05:37Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152024082356](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024082356) | 2026-12-14T22:20:07Z | 7 | success |
| [152024473947](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024473947) | 2026-12-14T22:33:09Z | 8 | success |
| [152024474825](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024474825) | 2026-12-14T22:46:17Z | 8 | success |
| [152116843564](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116843564) | 2026-12-15T00:13:36Z | 7 | success |
| [152135146179](https://github.com/ROCm/TheRock/actions/runs/49350253174/job/152135146179) | 2026-12-15T00:45:01Z | 11 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152024081123](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024081123) | 2026-12-14T22:02:32Z | 11 | failure |
| [152024081834](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024081834) | 2026-12-14T22:10:47Z | 12 | success |
| [152024082068](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024082068) | 2026-12-14T22:24:43Z | 12 | success |
| [152024474629](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024474629) | 2026-12-14T22:29:20Z | 12 | success |
| [152024475341](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024475341) | 2026-12-14T22:58:22Z | 12 | success |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [152024081198](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024081198) | 2026-12-14T22:03:21Z | 10 | failure |
| [152024082172](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024082172) | 2026-12-14T22:11:31Z | 10 | success |
| [152024082267](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024082267) | 2026-12-14T22:15:03Z | 10 | success |
| [152024474843](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024474843) | 2026-12-14T23:59:50Z | 10 | success |
| [152116844051](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116844051) | 2026-12-15T02:02:59Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151902798892](https://github.com/ROCm/TheRock/actions/runs/49341009448/job/151902798892) | 2026-12-14T19:03:58Z | 11 | success |
| [151902798312](https://github.com/ROCm/TheRock/actions/runs/49341009448/job/151902798312) | 2026-12-14T21:06:49Z | 11 | failure |
| [151972990425](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972990425) | 2026-12-14T21:10:08Z | 10 | success |
| [152024080845](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024080845) | 2026-12-14T23:28:27Z | 11 | failure |
| [152116842913](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116842913) | 2026-12-15T01:11:01Z | 11 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151972989847](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972989847) | 2026-12-14T21:16:52Z | 11 | failure |
| [152024080403](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024080403) | 2026-12-14T21:25:46Z | 10 | success |
| [152024080557](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024080557) | 2026-12-14T21:32:02Z | 10 | success |
| [152024080966](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024080966) | 2026-12-14T23:34:58Z | 10 | failure |
| [152116843443](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116843443) | 2026-12-15T00:38:01Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151587819528](https://github.com/ROCm/TheRock/actions/runs/49255241768/job/151587819528) | 2026-12-14T12:18:56Z | 11 | failure |
| [151861714562](https://github.com/ROCm/TheRock/actions/runs/49329369731/job/151861714562) | 2026-12-14T17:43:08Z | 12 | success |
| [151945311419](https://github.com/ROCm/TheRock/actions/runs/49350253174/job/151945311419) | 2026-12-14T20:18:57Z | 12 | success |
| [151972989673](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972989673) | 2026-12-14T22:22:19Z | 12 | failure |
| [152024475388](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024475388) | 2026-12-14T23:05:16Z | 11 | success |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [151945312689](https://github.com/ROCm/TheRock/actions/runs/49350253174/job/151945312689) | 2026-12-14T20:41:40Z | 18 | failure |
| [151972990350](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972990350) | 2026-12-14T21:16:00Z | 19 | failure |
| [152024081267](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024081267) | 2026-12-14T22:06:53Z | 19 | success |
| [152024082419](https://github.com/ROCm/TheRock/actions/runs/49368429580/job/152024082419) | 2026-12-14T22:32:34Z | 18 | success |
| [152024475273](https://github.com/ROCm/TheRock/actions/runs/49358441119/job/152024475273) | 2026-12-14T22:49:45Z | 19 | success |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [150793142619](https://github.com/ROCm/TheRock/actions/runs/49014068325/job/150793142619) | 2026-12-12T20:50:36Z | 17 | success |
| [150794310378](https://github.com/ROCm/TheRock/actions/runs/49014068325/job/150794310378) | 2026-12-12T21:24:24Z | 16 | failure |
| [151972990259](https://github.com/ROCm/TheRock/actions/runs/49357311513/job/151972990259) | 2026-12-14T20:56:48Z | 17 | success |
| [152116842834](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116842834) | 2026-12-15T00:03:05Z | 17 | failure |
| [152116843730](https://github.com/ROCm/TheRock/actions/runs/49397808009/job/152116843730) | 2026-12-15T00:52:11Z | 17 | failure |

</details>

[Run 24](https://github.com/auppari81/slow-machine-detector/actions/runs/49456593365) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
