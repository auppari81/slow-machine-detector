# Slow test machine status

Generated 2026-12-31T22:54:58Z

**14 flagged** · 7 clear · 7 stale · 0 with insufficient data

**599 distinct checks in 48 h.** Latest completion 2026-12-31T20:44:38Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 26 | 4 | 0 | 2026-12-31T18:59:43Z |
| wshctr-halobox-b13-01 | Flagged | open | 2 | 5.5 | 1 | 2026-12-31T19:02:45Z |
| wshctr-halobox-b48-05 | Flagged | open | 20 | 12 | 2 | 2026-12-31T19:55:50Z |
| wshsh1 | Flagged | open | 36 | 6 | 0 | 2026-12-31T18:43:24Z |
| wshsh11 | Flagged | open | 13 | 22 | 4 | 2026-12-31T19:11:41Z |
| wshsh14 | Flagged | open | 20 | 13 | 1 | 2026-12-31T18:49:17Z |
| wshsh15 | Flagged | open | 19 | 7 | 3 | 2026-12-31T18:53:08Z |
| wshsh16 | Flagged | open | 22 | 13 | 2 | 2026-12-31T18:42:36Z |
| wshsh2 | Flagged | open | 18 | 11 | 3 | 2026-12-31T20:14:33Z |
| wshsh3 | Flagged | open | 25 | 5 | 1 | 2026-12-31T19:17:03Z |
| wshsh4 | Flagged | open | 23 | 11 | 2 | 2026-12-31T18:47:05Z |
| wshsh5 | Flagged | open | 19 | 13 | 2 | 2026-12-31T20:44:38Z |
| wshsh6 | Flagged | open | 20 | 20 | 2 | 2026-12-31T18:41:51Z |
| wshsh8 | Flagged | open | 20 | 17 | 1 | 2026-12-31T19:00:55Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 40 | 1 | 0 | 2026-12-31T18:46:35Z |
| CS-ROC-DT043 | Clear | — | 42 | 1 | 1 | 2026-12-31T19:02:57Z |
| CS-RORDMZ-DT218 | Clear | — | 42 | 0 | 0 | 2026-12-31T18:44:33Z |
| CS-RORDMZ-DT238 | Clear | — | 49 | 0 | 0 | 2026-12-31T18:42:44Z |
| CS-RORDMZ-DT240 | Clear | — | 49 | 1 | 0 | 2026-12-31T18:47:11Z |
| CS-RORDMZ-DT242 | Clear | — | 43 | 1 | 0 | 2026-12-31T18:43:14Z |
| CS-RORDMZ-DT244 | Clear | — | 51 | 0 | 0 | 2026-12-31T18:44:20Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163987750988](https://github.com/ROCm/TheRock/actions/runs/52920058043/job/163987750988) | 2026-12-31T13:06:44Z | 5 | cancelled |
| [164150834216](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834216) | 2026-12-31T18:12:44Z | 4 | success |
| [164150835093](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835093) | 2026-12-31T18:23:03Z | 4 | success |
| [164150835475](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835475) | 2026-12-31T18:34:53Z | 4 | success |
| [164150836118](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150836118) | 2026-12-31T18:59:43Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164150834464](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834464) | 2026-12-31T18:27:57Z | 6 | success |
| [164150835323](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835323) | 2026-12-31T19:02:45Z | 5 | failure |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163873185894](https://github.com/ROCm/TheRock/actions/runs/52920058043/job/163873185894) | 2026-12-31T09:01:07Z | 11 | failure |
| [163879120238](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879120238) | 2026-12-31T10:52:28Z | 12 | success |
| [163879120370](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879120370) | 2026-12-31T11:38:45Z | 12 | failure |
| [163967018045](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967018045) | 2026-12-31T12:46:32Z | 11 | cancelled |
| [164150834198](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834198) | 2026-12-31T19:55:50Z | 12 | success |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163879120073](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879120073) | 2026-12-31T11:09:36Z | 6 | success |
| [164003932123](https://github.com/ROCm/TheRock/actions/runs/52920058043/job/164003932123) | 2026-12-31T13:27:55Z | 7 | success |
| [164150834892](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834892) | 2026-12-31T18:19:11Z | 2 | success |
| [164150835403](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835403) | 2026-12-31T18:39:57Z | 6 | success |
| [164150835778](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835778) | 2026-12-31T18:43:24Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163543056081](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543056081) | 2026-12-30T21:47:52Z | 22 | failure |
| [163764337741](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163764337741) | 2026-12-31T04:45:54Z | 21 | cancelled |
| [163784447542](https://github.com/ROCm/TheRock/actions/runs/52786832977/job/163784447542) | 2026-12-31T05:52:00Z | 22 | failure |
| [163873186716](https://github.com/ROCm/TheRock/actions/runs/52920058043/job/163873186716) | 2026-12-31T10:42:44Z | 22 | failure |
| [164150834526](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834526) | 2026-12-31T19:11:41Z | 22 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163879120182](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879120182) | 2026-12-31T11:46:06Z | 13 | cancelled |
| [163967015873](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967015873) | 2026-12-31T12:21:50Z | 12 | failure |
| [163987751564](https://github.com/ROCm/TheRock/actions/runs/52920058043/job/163987751564) | 2026-12-31T13:06:50Z | 13 | cancelled |
| [164150834083](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834083) | 2026-12-31T18:35:34Z | 13 | success |
| [164150835786](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835786) | 2026-12-31T18:49:17Z | 12 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163543055932](https://github.com/ROCm/TheRock/actions/runs/52819671199/job/163543055932) | 2026-12-30T21:16:55Z | 7 | failure |
| [163879118768](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118768) | 2026-12-31T10:39:33Z | 8 | failure |
| [163967017135](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967017135) | 2026-12-31T12:46:30Z | 7 | cancelled |
| [164150834814](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834814) | 2026-12-31T18:40:56Z | 8 | failure |
| [164150835714](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835714) | 2026-12-31T18:53:08Z | 7 | success |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163879120388](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879120388) | 2026-12-31T11:38:58Z | 13 | failure |
| [163967016777](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967016777) | 2026-12-31T12:21:44Z | 13 | failure |
| [163987751068](https://github.com/ROCm/TheRock/actions/runs/52920058043/job/163987751068) | 2026-12-31T13:06:50Z | 14 | cancelled |
| [164150833618](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150833618) | 2026-12-31T18:11:13Z | 13 | success |
| [164150834367](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834367) | 2026-12-31T18:42:36Z | 13 | success |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163879119050](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879119050) | 2026-12-31T10:22:32Z | 11 | success |
| [163879118786](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118786) | 2026-12-31T11:25:43Z | 11 | failure |
| [163967018535](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967018535) | 2026-12-31T12:25:42Z | 11 | failure |
| [164150834582](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834582) | 2026-12-31T18:11:17Z | 11 | success |
| [164150834930](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834930) | 2026-12-31T20:14:33Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163879119919](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879119919) | 2026-12-31T11:00:42Z | 5 | success |
| [163987750666](https://github.com/ROCm/TheRock/actions/runs/52920058043/job/163987750666) | 2026-12-31T12:52:50Z | 5 | success |
| [164150833677](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150833677) | 2026-12-31T18:11:23Z | 6 | success |
| [164150835039](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835039) | 2026-12-31T18:14:22Z | 5 | success |
| [164150835051](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835051) | 2026-12-31T19:17:03Z | 9 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163967018371](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967018371) | 2026-12-31T12:21:34Z | 11 | failure |
| [163987751403](https://github.com/ROCm/TheRock/actions/runs/52920058043/job/163987751403) | 2026-12-31T13:06:40Z | 11 | cancelled |
| [164003932111](https://github.com/ROCm/TheRock/actions/runs/52920058043/job/164003932111) | 2026-12-31T13:32:55Z | 11 | cancelled |
| [164150834390](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834390) | 2026-12-31T18:14:08Z | 11 | success |
| [164150835115](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835115) | 2026-12-31T18:47:05Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163873187022](https://github.com/ROCm/TheRock/actions/runs/52920058043/job/163873187022) | 2026-12-31T10:14:59Z | 13 | success |
| [163879118824](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118824) | 2026-12-31T11:46:11Z | 13 | cancelled |
| [163967015898](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967015898) | 2026-12-31T12:46:38Z | 13 | cancelled |
| [164150834509](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834509) | 2026-12-31T18:41:11Z | 13 | failure |
| [164150834388](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834388) | 2026-12-31T20:44:38Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163873186466](https://github.com/ROCm/TheRock/actions/runs/52920058043/job/163873186466) | 2026-12-31T09:37:42Z | 20 | success |
| [163873186829](https://github.com/ROCm/TheRock/actions/runs/52920058043/job/163873186829) | 2026-12-31T09:58:21Z | 21 | success |
| [163879118744](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118744) | 2026-12-31T10:07:51Z | 20 | success |
| [163879118982](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118982) | 2026-12-31T11:12:08Z | 19 | failure |
| [164150834910](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834910) | 2026-12-31T18:41:51Z | 20 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163879118817](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118817) | 2026-12-31T11:46:19Z | 17 | cancelled |
| [163967017978](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967017978) | 2026-12-31T12:46:44Z | 17 | cancelled |
| [164150834346](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834346) | 2026-12-31T18:21:13Z | 17 | success |
| [164150835190](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835190) | 2026-12-31T18:26:56Z | 17 | success |
| [164150835405](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835405) | 2026-12-31T19:00:55Z | 17 | failure |

</details>

[Run 281](https://github.com/auppari81/slow-machine-detector/actions/runs/53051586854) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
