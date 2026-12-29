# Slow test machine status

Generated 2026-12-29T13:11:51Z

**13 flagged** · 7 clear · 8 stale · 0 with insufficient data

**448 distinct checks in 48 h.** Latest completion 2026-12-29T10:12:00Z. This poll removed 74 repeated job IDs and 286 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 21 | 5 | 0 | 2026-12-29T09:53:03Z |
| wshctr-halobox-b48-05 | Flagged | open | 14 | 12 | 3 | 2026-12-29T10:12:00Z |
| wshsh1 | Flagged | open | 38 | 6 | 0 | 2026-12-29T09:40:21Z |
| wshsh11 | Flagged | open | 14 | 22 | 1 | 2026-12-29T09:32:58Z |
| wshsh14 | Flagged | open | 15 | 13 | 1 | 2026-12-29T09:41:24Z |
| wshsh15 | Flagged | open | 9 | 8 | 2 | 2026-12-29T09:31:40Z |
| wshsh16 | Flagged | open | 13 | 13 | 4 | 2026-12-29T09:51:38Z |
| wshsh2 | Flagged | open | 15 | 11 | 1 | 2026-12-29T09:37:34Z |
| wshsh3 | Flagged | open | 22 | 3 | 1 | 2026-12-29T09:33:47Z |
| wshsh4 | Flagged | open | 11 | 11 | 4 | 2026-12-29T09:39:48Z |
| wshsh5 | Flagged | open | 13 | 13 | 5 | 2026-12-29T09:40:14Z |
| wshsh6 | Flagged | open | 11 | 20 | 5 | 2026-12-29T09:40:42Z |
| wshsh8 | Flagged | open | 11 | 18 | 0 | 2026-12-29T08:15:46Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshctr-halobox-b13-01 | Stale | open | 0 | 5 | 1 | 2026-12-26T10:47:09Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 38 | 0 | 0 | 2026-12-29T09:49:24Z |
| CS-ROC-DT043 | Clear | — | 33 | 1 | 1 | 2026-12-29T09:44:12Z |
| CS-RORDMZ-DT218 | Clear | — | 38 | 0 | 0 | 2026-12-29T09:41:25Z |
| CS-RORDMZ-DT238 | Clear | — | 32 | 0 | 0 | 2026-12-29T09:40:08Z |
| CS-RORDMZ-DT240 | Clear | — | 31 | 0 | 0 | 2026-12-29T09:36:51Z |
| CS-RORDMZ-DT242 | Clear | — | 35 | 1 | 0 | 2026-12-29T09:09:04Z |
| CS-RORDMZ-DT244 | Clear | — | 34 | 1 | 0 | 2026-12-29T09:40:12Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162294657075](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294657075) | 2026-12-29T07:16:11Z | 4 | success |
| [162332967897](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332967897) | 2026-12-29T07:54:14Z | 5 | success |
| [162332969470](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332969470) | 2026-12-29T08:09:06Z | 4 | success |
| [162355246906](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355246906) | 2026-12-29T09:28:33Z | 5 | success |
| [162355247382](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247382) | 2026-12-29T09:53:03Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162132977735](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162132977735) | 2026-12-29T01:19:45Z | 11 | cancelled |
| [162220269275](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/162220269275) | 2026-12-29T03:55:41Z | 12 | failure |
| [162294658110](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658110) | 2026-12-29T07:15:21Z | 11 | failure |
| [162332968307](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332968307) | 2026-12-29T08:39:31Z | 12 | failure |
| [162355247249](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247249) | 2026-12-29T10:12:00Z | 12 | cancelled |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162332971171](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332971171) | 2026-12-29T08:42:37Z | 6 | success |
| [162355246698](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355246698) | 2026-12-29T08:50:30Z | 6 | success |
| [162355247275](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247275) | 2026-12-29T09:30:21Z | 6 | success |
| [162355247620](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247620) | 2026-12-29T09:33:14Z | 7 | success |
| [162355247519](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247519) | 2026-12-29T09:40:21Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162332967949](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332967949) | 2026-12-29T08:02:47Z | 22 | success |
| [162332970195](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332970195) | 2026-12-29T08:37:15Z | 22 | failure |
| [162355246464](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355246464) | 2026-12-29T08:42:17Z | 22 | success |
| [162355247528](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247528) | 2026-12-29T09:27:18Z | 22 | success |
| [162355247637](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247637) | 2026-12-29T09:32:58Z | 22 | success |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162332969967](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332969967) | 2026-12-29T08:36:15Z | 13 | failure |
| [162355246365](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355246365) | 2026-12-29T09:02:32Z | 16 | success |
| [162355247048](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247048) | 2026-12-29T09:20:13Z | 12 | success |
| [162355247400](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247400) | 2026-12-29T09:28:30Z | 13 | success |
| [162355247376](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247376) | 2026-12-29T09:41:24Z | 13 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161907897698](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907897698) | 2026-12-28T18:52:03Z | 8 | success |
| [162007877673](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877673) | 2026-12-28T20:49:43Z | 8 | failure |
| [162033350909](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033350909) | 2026-12-28T22:03:39Z | 8 | failure |
| [162332968177](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332968177) | 2026-12-29T09:11:44Z | 8 | success |
| [162355247476](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247476) | 2026-12-29T09:31:40Z | 7 | success |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162294658015](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658015) | 2026-12-29T06:46:41Z | 13 | failure |
| [162331517350](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162331517350) | 2026-12-29T07:36:41Z | 13 | success |
| [162332968159](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332968159) | 2026-12-29T08:39:48Z | 13 | failure |
| [162355246752](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355246752) | 2026-12-29T09:13:51Z | 13 | failure |
| [162355247435](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247435) | 2026-12-29T09:51:38Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162332968360](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332968360) | 2026-12-29T07:43:21Z | 11 | success |
| [162332968504](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332968504) | 2026-12-29T07:59:32Z | 11 | success |
| [162332969899](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332969899) | 2026-12-29T08:07:45Z | 11 | success |
| [162332970155](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332970155) | 2026-12-29T08:34:44Z | 11 | success |
| [162355246124](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355246124) | 2026-12-29T09:37:34Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162332969924](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332969924) | 2026-12-29T08:50:04Z | 3 | failure |
| [162355246991](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355246991) | 2026-12-29T09:23:03Z | 3 | success |
| [162355247304](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247304) | 2026-12-29T09:27:58Z | 3 | success |
| [162355247726](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247726) | 2026-12-29T09:31:01Z | 3 | success |
| [162355247703](https://github.com/ROCm/TheRock/actions/runs/52469880226/job/162355247703) | 2026-12-29T09:33:47Z | 2 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161907897457](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907897457) | 2026-12-28T18:06:17Z | 11 | failure |
| [162007877150](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877150) | 2026-12-28T20:49:42Z | 11 | failure |
| [162033351793](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351793) | 2026-12-28T21:09:25Z | 15 | success |
| [162033352524](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352524) | 2026-12-28T21:48:39Z | 11 | failure |
| [162332967847](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332967847) | 2026-12-29T09:39:48Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162033353585](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033353585) | 2026-12-28T22:08:06Z | 13 | failure |
| [162185954784](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162185954784) | 2026-12-29T02:34:38Z | 13 | failure |
| [162294657908](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294657908) | 2026-12-29T06:46:32Z | 14 | failure |
| [162294658013](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658013) | 2026-12-29T07:19:58Z | 13 | failure |
| [162332967849](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332967849) | 2026-12-29T09:40:14Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162007877047](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877047) | 2026-12-28T20:50:35Z | 20 | failure |
| [162033351632](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351632) | 2026-12-28T23:04:21Z | 22 | failure |
| [162168222238](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162168222238) | 2026-12-29T01:56:27Z | 20 | failure |
| [162294658038](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658038) | 2026-12-29T06:47:53Z | 20 | failure |
| [162332968077](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332968077) | 2026-12-29T09:40:42Z | 20 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162033352630](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352630) | 2026-12-28T21:46:14Z | 17 | success |
| [162132977328](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162132977328) | 2026-12-29T01:20:07Z | 20 | cancelled |
| [162168223756](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162168223756) | 2026-12-29T02:00:21Z | 18 | cancelled |
| [162332969859](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332969859) | 2026-12-29T08:11:03Z | 18 | success |
| [162332971149](https://github.com/ROCm/TheRock/actions/runs/52464335838/job/162332971149) | 2026-12-29T08:15:46Z | 17 | success |

</details>

[Run 244](https://github.com/auppari81/slow-machine-detector/actions/runs/52523887582) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
