# Slow test machine status

Generated 2027-01-01T05:06:29Z

**14 flagged** · 7 clear · 7 stale · 0 with insufficient data

**587 distinct checks in 48 h.** Latest completion 2027-01-01T04:42:42Z. This poll removed 51 repeated job IDs and 142 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 22 | 4 | 0 | 2026-12-31T20:59:22Z |
| wshctr-halobox-b13-01 | Flagged | open | 6 | 5 | 2 | 2026-12-31T22:16:13Z |
| wshctr-halobox-b48-05 | Flagged | open | 19 | 11 | 1 | 2026-12-31T20:53:58Z |
| wshsh1 | Flagged | open | 34 | 6 | 0 | 2026-12-31T21:02:16Z |
| wshsh11 | Flagged | open | 14 | 22 | 4 | 2027-01-01T03:46:11Z |
| wshsh14 | Flagged | open | 20 | 13 | 1 | 2026-12-31T21:22:15Z |
| wshsh15 | Flagged | open | 19 | 8 | 2 | 2026-12-31T21:20:15Z |
| wshsh16 | Flagged | open | 20 | 13 | 0 | 2026-12-31T20:56:28Z |
| wshsh2 | Flagged | open | 18 | 11 | 2 | 2026-12-31T20:52:59Z |
| wshsh3 | Flagged | open | 27 | 5 | 2 | 2027-01-01T04:24:08Z |
| wshsh4 | Flagged | open | 23 | 11 | 2 | 2026-12-31T22:41:30Z |
| wshsh5 | Flagged | open | 18 | 13 | 2 | 2026-12-31T20:58:12Z |
| wshsh6 | Flagged | open | 19 | 20 | 2 | 2026-12-31T21:04:35Z |
| wshsh8 | Flagged | open | 18 | 17 | 2 | 2026-12-31T21:34:25Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 41 | 1 | 0 | 2027-01-01T03:28:38Z |
| CS-ROC-DT043 | Clear | — | 43 | 1 | 0 | 2027-01-01T04:42:42Z |
| CS-RORDMZ-DT218 | Clear | — | 42 | 1 | 1 | 2026-12-31T21:00:24Z |
| CS-RORDMZ-DT238 | Clear | — | 48 | 1 | 0 | 2026-12-31T20:58:05Z |
| CS-RORDMZ-DT240 | Clear | — | 46 | 1 | 0 | 2027-01-01T03:45:42Z |
| CS-RORDMZ-DT242 | Clear | — | 43 | 1 | 0 | 2027-01-01T03:29:18Z |
| CS-RORDMZ-DT244 | Clear | — | 47 | 1 | 0 | 2027-01-01T04:08:14Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164150834216](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834216) | 2026-12-31T18:12:44Z | 4 | success |
| [164150835093](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835093) | 2026-12-31T18:23:03Z | 4 | success |
| [164150835475](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835475) | 2026-12-31T18:34:53Z | 4 | success |
| [164150836118](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150836118) | 2026-12-31T18:59:43Z | 4 | success |
| [164215900201](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900201) | 2026-12-31T20:59:22Z | 6 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164150835323](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835323) | 2026-12-31T19:02:45Z | 5 | failure |
| [164215170397](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215170397) | 2026-12-31T20:30:12Z | 5 | success |
| [164215900389](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900389) | 2026-12-31T20:32:32Z | 6 | success |
| [164215900335](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900335) | 2026-12-31T20:42:14Z | 5 | success |
| [164215900502](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900502) | 2026-12-31T22:16:13Z | 5 | failure |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163879120370](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879120370) | 2026-12-31T11:38:45Z | 12 | failure |
| [163967018045](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967018045) | 2026-12-31T12:46:32Z | 11 | cancelled |
| [164150834198](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834198) | 2026-12-31T19:55:50Z | 12 | success |
| [164215900482](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900482) | 2026-12-31T20:38:24Z | 11 | success |
| [164215900530](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900530) | 2026-12-31T20:53:58Z | 11 | success |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164150834892](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834892) | 2026-12-31T18:19:11Z | 2 | success |
| [164150835403](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835403) | 2026-12-31T18:39:57Z | 6 | success |
| [164150835778](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835778) | 2026-12-31T18:43:24Z | 6 | success |
| [164215900325](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900325) | 2026-12-31T20:42:13Z | 6 | success |
| [164215900627](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900627) | 2026-12-31T21:02:16Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163873186716](https://github.com/ROCm/TheRock/actions/runs/52920058043/job/163873186716) | 2026-12-31T10:42:44Z | 22 | failure |
| [164150834526](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834526) | 2026-12-31T19:11:41Z | 22 | failure |
| [164215900242](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900242) | 2026-12-31T20:40:59Z | 22 | success |
| [164215901052](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215901052) | 2026-12-31T21:25:37Z | 23 | failure |
| [164366021669](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164366021669) | 2027-01-01T03:46:11Z | 22 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164150834083](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834083) | 2026-12-31T18:35:34Z | 13 | success |
| [164150835786](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835786) | 2026-12-31T18:49:17Z | 12 | success |
| [164215900290](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900290) | 2026-12-31T20:43:51Z | 13 | success |
| [164215900981](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900981) | 2026-12-31T20:48:14Z | 13 | success |
| [164215901246](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215901246) | 2026-12-31T21:22:15Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164150834814](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834814) | 2026-12-31T18:40:56Z | 8 | failure |
| [164150835714](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835714) | 2026-12-31T18:53:08Z | 7 | success |
| [164215900198](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900198) | 2026-12-31T20:43:42Z | 8 | success |
| [164215900882](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900882) | 2026-12-31T20:47:20Z | 8 | success |
| [164215901049](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215901049) | 2026-12-31T21:20:15Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164150833618](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150833618) | 2026-12-31T18:11:13Z | 13 | success |
| [164150834367](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834367) | 2026-12-31T18:42:36Z | 13 | success |
| [164215900351](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900351) | 2026-12-31T20:44:20Z | 12 | success |
| [164215900866](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900866) | 2026-12-31T20:52:49Z | 12 | success |
| [164215901140](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215901140) | 2026-12-31T20:56:28Z | 13 | success |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163967018535](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967018535) | 2026-12-31T12:25:42Z | 11 | failure |
| [164150834582](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834582) | 2026-12-31T18:11:17Z | 11 | success |
| [164150834930](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834930) | 2026-12-31T20:14:33Z | 11 | failure |
| [164215900378](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900378) | 2026-12-31T20:44:32Z | 11 | success |
| [164215900748](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900748) | 2026-12-31T20:52:59Z | 11 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164215900379](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900379) | 2026-12-31T20:43:37Z | 5 | success |
| [164215900868](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900868) | 2026-12-31T20:47:03Z | 6 | success |
| [164215900693](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900693) | 2026-12-31T22:43:12Z | 5 | failure |
| [164366022075](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164366022075) | 2027-01-01T03:48:57Z | 5 | cancelled |
| [164382018051](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164382018051) | 2027-01-01T04:24:08Z | 5 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164003932111](https://github.com/ROCm/TheRock/actions/runs/52920058043/job/164003932111) | 2026-12-31T13:32:55Z | 11 | cancelled |
| [164150834390](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834390) | 2026-12-31T18:14:08Z | 11 | success |
| [164150835115](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835115) | 2026-12-31T18:47:05Z | 11 | failure |
| [164215900179](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900179) | 2026-12-31T20:38:39Z | 13 | success |
| [164215900544](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900544) | 2026-12-31T22:41:30Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163967015898](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967015898) | 2026-12-31T12:46:38Z | 13 | cancelled |
| [164150834509](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834509) | 2026-12-31T18:41:11Z | 13 | failure |
| [164150834388](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834388) | 2026-12-31T20:44:38Z | 12 | failure |
| [164215900619](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900619) | 2026-12-31T20:48:56Z | 13 | success |
| [164215901000](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215901000) | 2026-12-31T20:58:12Z | 12 | success |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163873186829](https://github.com/ROCm/TheRock/actions/runs/52920058043/job/163873186829) | 2026-12-31T09:58:21Z | 21 | success |
| [163879118744](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118744) | 2026-12-31T10:07:51Z | 20 | success |
| [163879118982](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163879118982) | 2026-12-31T11:12:08Z | 19 | failure |
| [164150834910](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834910) | 2026-12-31T18:41:51Z | 20 | failure |
| [164215899974](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215899974) | 2026-12-31T21:04:35Z | 20 | success |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [163967017978](https://github.com/ROCm/TheRock/actions/runs/52921685716/job/163967017978) | 2026-12-31T12:46:44Z | 17 | cancelled |
| [164150834346](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150834346) | 2026-12-31T18:21:13Z | 17 | success |
| [164150835190](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835190) | 2026-12-31T18:26:56Z | 17 | success |
| [164150835405](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164150835405) | 2026-12-31T19:00:55Z | 17 | failure |
| [164215900418](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900418) | 2026-12-31T21:34:25Z | 18 | failure |

</details>

[Run 285](https://github.com/auppari81/slow-machine-detector/actions/runs/53091148093) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
