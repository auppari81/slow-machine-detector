# Slow test machine status

Generated 2026-12-17T15:52:25Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**912 distinct checks in 48 h.** Latest completion 2026-12-17T14:29:53Z. This poll removed 60 repeated job IDs and 95 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 46 | 3 | 0 | 2026-12-17T13:10:17Z |
| wshctr-halobox-b13-01 | Flagged | open | 74 | 5 | 5 | 2026-12-17T12:39:41Z |
| wshctr-halobox-b48-05 | Flagged | open | 28 | 11 | 4 | 2026-12-17T11:25:14Z |
| wshsh11 | Flagged | open | 29 | 21 | 4 | 2026-12-17T11:39:23Z |
| wshsh14 | Flagged | open | 26 | 12 | 3 | 2026-12-17T14:04:12Z |
| wshsh15 | Flagged | open | 28 | 7 | 1 | 2026-12-17T13:29:06Z |
| wshsh16 | Flagged | open | 29 | 12 | 3 | 2026-12-17T13:05:48Z |
| wshsh2 | Flagged | open | 30 | 10 | 2 | 2026-12-17T13:54:53Z |
| wshsh3 | Flagged | open | 25 | 11 | 4 | 2026-12-17T08:16:26Z |
| wshsh4 | Flagged | open | 33 | 10 | 2 | 2026-12-17T12:53:23Z |
| wshsh5 | Flagged | open | 22 | 12 | 5 | 2026-12-17T12:11:24Z |
| wshsh6 | Flagged | open | 28 | 18 | 3 | 2026-12-17T12:59:56Z |
| wshsh8 | Flagged | open | 23 | 16 | 4 | 2026-12-17T14:29:53Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 63 | 0 | 0 | 2026-12-17T12:36:58Z |
| CS-ROC-DT043 | Clear | — | 67 | 0 | 1 | 2026-12-17T10:40:48Z |
| CS-RORDMZ-DT218 | Clear | — | 72 | 1 | 0 | 2026-12-17T12:52:35Z |
| CS-RORDMZ-DT238 | Clear | — | 74 | 0 | 0 | 2026-12-17T12:39:10Z |
| CS-RORDMZ-DT240 | Clear | — | 77 | 0 | 0 | 2026-12-17T12:47:04Z |
| CS-RORDMZ-DT242 | Clear | — | 67 | 1 | 0 | 2026-12-17T11:21:19Z |
| CS-RORDMZ-DT244 | Clear | — | 71 | 1 | 0 | 2026-12-17T10:49:44Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154120489022](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120489022) | 2026-12-17T08:26:33Z | 2 | success |
| [154226348211](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226348211) | 2026-12-17T10:41:55Z | 3 | success |
| [154252622596](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154252622596) | 2026-12-17T11:13:01Z | 3 | success |
| [154289844799](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154289844799) | 2026-12-17T12:48:57Z | 3 | success |
| [154320358359](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154320358359) | 2026-12-17T13:10:17Z | 3 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154299482844](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154299482844) | 2026-12-17T12:24:53Z | 5 | failure |
| [154299484811](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154299484811) | 2026-12-17T12:28:35Z | 5 | failure |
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
| [154034866336](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034866336) | 2026-12-17T04:55:57Z | 22 | success |
| [154117252466](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252466) | 2026-12-17T07:42:45Z | 21 | failure |
| [154120488578](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120488578) | 2026-12-17T08:19:01Z | 20 | failure |
| [154226346476](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226346476) | 2026-12-17T10:56:39Z | 21 | failure |
| [154252621500](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154252621500) | 2026-12-17T11:39:23Z | 20 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154117253040](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117253040) | 2026-12-17T07:50:46Z | 12 | failure |
| [154120489339](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120489339) | 2026-12-17T09:54:49Z | 12 | failure |
| [154226346854](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226346854) | 2026-12-17T11:00:10Z | 13 | failure |
| [154252621488](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154252621488) | 2026-12-17T12:20:32Z | 13 | cancelled |
| [154299483506](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154299483506) | 2026-12-17T14:04:12Z | 12 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154117252476](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252476) | 2026-12-17T07:16:43Z | 8 | success |
| [154117252381](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252381) | 2026-12-17T07:19:54Z | 7 | success |
| [154117253507](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117253507) | 2026-12-17T08:42:19Z | 7 | success |
| [154226346537](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226346537) | 2026-12-17T12:25:02Z | 8 | cancelled |
| [154299483983](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154299483983) | 2026-12-17T13:29:06Z | 7 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154117253285](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117253285) | 2026-12-17T07:22:37Z | 13 | success |
| [154120487345](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120487345) | 2026-12-17T07:57:07Z | 12 | failure |
| [154226346736](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226346736) | 2026-12-17T10:55:21Z | 12 | success |
| [154252621406](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154252621406) | 2026-12-17T11:38:24Z | 13 | failure |
| [154302127890](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154302127890) | 2026-12-17T13:05:48Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154034866515](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034866515) | 2026-12-17T04:50:01Z | 10 | success |
| [154117252505](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252505) | 2026-12-17T08:12:18Z | 11 | failure |
| [154226346677](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226346677) | 2026-12-17T10:55:44Z | 10 | failure |
| [154252621519](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154252621519) | 2026-12-17T12:20:47Z | 10 | cancelled |
| [154299483510](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154299483510) | 2026-12-17T13:54:53Z | 10 | success |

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
| [154120488658](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120488658) | 2026-12-17T07:56:18Z | 11 | success |
| [154226346942](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226346942) | 2026-12-17T10:26:05Z | 10 | success |
| [154226729805](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154226729805) | 2026-12-17T11:03:32Z | 10 | failure |
| [154252622189](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154252622189) | 2026-12-17T12:20:24Z | 11 | cancelled |
| [154289845293](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154289845293) | 2026-12-17T12:53:23Z | 10 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154034865544](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034865544) | 2026-12-17T06:28:02Z | 12 | failure |
| [154117252794](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252794) | 2026-12-17T07:42:31Z | 12 | failure |
| [154120488774](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120488774) | 2026-12-17T08:17:13Z | 11 | failure |
| [154226731733](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154226731733) | 2026-12-17T11:06:54Z | 12 | failure |
| [154252622778](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154252622778) | 2026-12-17T12:11:24Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154117252567](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252567) | 2026-12-17T07:21:05Z | 22 | success |
| [154117253372](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117253372) | 2026-12-17T07:56:40Z | 19 | failure |
| [154226346217](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226346217) | 2026-12-17T10:57:37Z | 18 | failure |
| [154252622253](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154252622253) | 2026-12-17T12:20:44Z | 18 | cancelled |
| [154299483464](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154299483464) | 2026-12-17T12:59:56Z | 18 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154010431238](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010431238) | 2026-12-17T05:30:11Z | 17 | failure |
| [154117252424](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117252424) | 2026-12-17T07:42:02Z | 16 | failure |
| [154117253820](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154117253820) | 2026-12-17T09:45:43Z | 16 | failure |
| [154226347222](https://github.com/ROCm/TheRock/actions/runs/49979590243/job/154226347222) | 2026-12-17T12:25:12Z | 16 | cancelled |
| [154299484472](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154299484472) | 2026-12-17T14:29:53Z | 16 | failure |

</details>

[Run 59](https://github.com/auppari81/slow-machine-detector/actions/runs/50091759745) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
