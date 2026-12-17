# Slow test machine status

Generated 2026-12-17T14:07:46Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**923 distinct checks in 48 h.** Latest completion 2026-12-17T13:10:17Z. This poll removed 73 repeated job IDs and 269 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 48 | 3 | 0 | 2026-12-17T13:10:17Z |
| wshctr-halobox-b13-01 | Flagged | open | 70 | 5 | 5 | 2026-12-17T12:39:41Z |
| wshctr-halobox-b48-05 | Flagged | open | 29 | 11 | 4 | 2026-12-17T11:25:14Z |
| wshsh11 | Flagged | open | 29 | 21 | 4 | 2026-12-17T10:56:39Z |
| wshsh14 | Flagged | open | 24 | 12 | 4 | 2026-12-17T11:00:10Z |
| wshsh15 | Flagged | open | 28 | 8 | 1 | 2026-12-17T12:25:02Z |
| wshsh16 | Flagged | open | 30 | 12 | 2 | 2026-12-17T13:05:48Z |
| wshsh2 | Flagged | open | 28 | 10 | 3 | 2026-12-17T10:55:44Z |
| wshsh3 | Flagged | open | 26 | 11 | 4 | 2026-12-17T08:16:26Z |
| wshsh4 | Flagged | open | 34 | 10 | 3 | 2026-12-17T12:53:23Z |
| wshsh5 | Flagged | open | 23 | 12 | 5 | 2026-12-17T11:06:54Z |
| wshsh6 | Flagged | open | 27 | 19 | 3 | 2026-12-17T10:57:37Z |
| wshsh8 | Flagged | open | 23 | 16 | 4 | 2026-12-17T12:25:12Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 64 | 1 | 0 | 2026-12-17T12:36:58Z |
| CS-ROC-DT043 | Clear | — | 70 | 0 | 1 | 2026-12-17T10:40:48Z |
| CS-RORDMZ-DT218 | Clear | — | 74 | 1 | 0 | 2026-12-17T12:52:35Z |
| CS-RORDMZ-DT238 | Clear | — | 74 | 0 | 0 | 2026-12-17T12:39:10Z |
| CS-RORDMZ-DT240 | Clear | — | 78 | 0 | 0 | 2026-12-17T12:47:04Z |
| CS-RORDMZ-DT242 | Clear | — | 71 | 1 | 0 | 2026-12-17T10:32:15Z |
| CS-RORDMZ-DT244 | Clear | — | 73 | 1 | 0 | 2026-12-17T10:49:44Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154117253417](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117253417) | 2026-12-17T07:48:32Z | 2 | success |
| [154120489022](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120489022) | 2026-12-17T08:26:33Z | 2 | success |
| [154226348211](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226348211) | 2026-12-17T10:41:55Z | 3 | success |
| [154289844799](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154289844799) | 2026-12-17T12:48:57Z | 3 | success |
| [154320358359](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154320358359) | 2026-12-17T13:10:17Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154226348513](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226348513) | 2026-12-17T10:28:46Z | 5 | failure |
| [154226732378](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154226732378) | 2026-12-17T10:32:50Z | 5 | failure |
| [154302126917](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154302126917) | 2026-12-17T12:32:09Z | 5 | failure |
| [154302128301](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154302128301) | 2026-12-17T12:36:07Z | 5 | failure |
| [154302130316](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154302130316) | 2026-12-17T12:39:41Z | 5 | failure |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153837857182](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153837857182) | 2026-12-16T22:39:22Z | 11 | failure |
| [154010430771](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010430771) | 2026-12-17T03:44:37Z | 11 | failure |
| [154010431720](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010431720) | 2026-12-17T04:54:24Z | 10 | failure |
| [154117252650](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252650) | 2026-12-17T08:35:13Z | 10 | success |
| [154226347106](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226347106) | 2026-12-17T11:25:14Z | 11 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154034745527](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/154034745527) | 2026-12-17T04:39:48Z | 20 | failure |
| [154034866336](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034866336) | 2026-12-17T04:55:57Z | 22 | success |
| [154117252466](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252466) | 2026-12-17T07:42:45Z | 21 | failure |
| [154120488578](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120488578) | 2026-12-17T08:19:01Z | 20 | failure |
| [154226346476](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226346476) | 2026-12-17T10:56:39Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154034865528](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034865528) | 2026-12-17T06:27:38Z | 12 | failure |
| [154117252497](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252497) | 2026-12-17T07:17:29Z | 12 | success |
| [154117253040](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117253040) | 2026-12-17T07:50:46Z | 12 | failure |
| [154120489339](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120489339) | 2026-12-17T09:54:49Z | 12 | failure |
| [154226346854](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226346854) | 2026-12-17T11:00:10Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154034865244](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034865244) | 2026-12-17T05:07:53Z | 8 | failure |
| [154117252476](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252476) | 2026-12-17T07:16:43Z | 8 | success |
| [154117252381](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252381) | 2026-12-17T07:19:54Z | 7 | success |
| [154117253507](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117253507) | 2026-12-17T08:42:19Z | 7 | success |
| [154226346537](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226346537) | 2026-12-17T12:25:02Z | 8 | cancelled |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154117252314](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252314) | 2026-12-17T07:18:04Z | 12 | success |
| [154117253285](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117253285) | 2026-12-17T07:22:37Z | 13 | success |
| [154120487345](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120487345) | 2026-12-17T07:57:07Z | 12 | failure |
| [154226346736](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226346736) | 2026-12-17T10:55:21Z | 12 | success |
| [154302127890](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154302127890) | 2026-12-17T13:05:48Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154010430756](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010430756) | 2026-12-17T04:30:28Z | 10 | failure |
| [154034866001](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034866001) | 2026-12-17T04:43:41Z | 10 | success |
| [154034866515](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034866515) | 2026-12-17T04:50:01Z | 10 | success |
| [154117252505](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252505) | 2026-12-17T08:12:18Z | 11 | failure |
| [154226346677](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226346677) | 2026-12-17T10:55:44Z | 10 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153836770893](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153836770893) | 2026-12-16T21:58:39Z | 11 | success |
| [153837857012](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153837857012) | 2026-12-17T00:02:49Z | 11 | failure |
| [154034866173](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034866173) | 2026-12-17T05:06:10Z | 11 | failure |
| [154117252782](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252782) | 2026-12-17T07:42:14Z | 12 | failure |
| [154120488563](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120488563) | 2026-12-17T08:16:26Z | 11 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154117252503](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252503) | 2026-12-17T07:46:15Z | 10 | failure |
| [154120488658](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120488658) | 2026-12-17T07:56:18Z | 11 | success |
| [154226346942](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226346942) | 2026-12-17T10:26:05Z | 10 | success |
| [154226729805](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154226729805) | 2026-12-17T11:03:32Z | 10 | failure |
| [154289845293](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154289845293) | 2026-12-17T12:53:23Z | 10 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154010431999](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010431999) | 2026-12-17T04:24:30Z | 13 | failure |
| [154034865544](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034865544) | 2026-12-17T06:28:02Z | 12 | failure |
| [154117252794](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252794) | 2026-12-17T07:42:31Z | 12 | failure |
| [154120488774](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120488774) | 2026-12-17T08:17:13Z | 11 | failure |
| [154226731733](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154226731733) | 2026-12-17T11:06:54Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154010431256](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010431256) | 2026-12-17T03:22:51Z | 19 | success |
| [154010431342](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010431342) | 2026-12-17T05:26:53Z | 18 | failure |
| [154117252567](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252567) | 2026-12-17T07:21:05Z | 22 | success |
| [154117253372](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117253372) | 2026-12-17T07:56:40Z | 19 | failure |
| [154226346217](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226346217) | 2026-12-17T10:57:37Z | 18 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153958778056](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153958778056) | 2026-12-17T03:26:22Z | 21 | failure |
| [154010431238](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010431238) | 2026-12-17T05:30:11Z | 17 | failure |
| [154117252424](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252424) | 2026-12-17T07:42:02Z | 16 | failure |
| [154117253820](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117253820) | 2026-12-17T09:45:43Z | 16 | failure |
| [154226347222](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226347222) | 2026-12-17T12:25:12Z | 16 | cancelled |

</details>

[Run 58](https://github.com/auppari81/slow-machine-detector/actions/runs/50066658998) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
