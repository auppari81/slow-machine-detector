# Slow test machine status

Generated 2027-01-02T14:58:32Z

**14 flagged** · 7 clear · 7 stale · 0 with insufficient data

**614 distinct checks in 48 h.** Latest completion 2027-01-02T10:45:14Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 22 | 4 | 1 | 2027-01-02T06:21:39Z |
| wshctr-halobox-b13-01 | Flagged | open | 31 | 5 | 2 | 2027-01-02T10:30:41Z |
| wshctr-halobox-b48-05 | Flagged | open | 21 | 11 | 1 | 2027-01-02T10:09:20Z |
| wshsh1 | Flagged | open | 40 | 7 | 0 | 2027-01-02T09:34:20Z |
| wshsh11 | Flagged | open | 16 | 22 | 3 | 2027-01-02T10:45:14Z |
| wshsh14 | Flagged | open | 21 | 13 | 1 | 2027-01-02T08:47:01Z |
| wshsh15 | Flagged | open | 7 | 8 | 3 | 2027-01-01T07:15:16Z |
| wshsh16 | Flagged | open | 15 | 13 | 4 | 2027-01-02T07:18:52Z |
| wshsh2 | Flagged | open | 18 | 11 | 2 | 2027-01-02T08:51:16Z |
| wshsh3 | Flagged | open | 21 | 5 | 1 | 2027-01-02T09:44:57Z |
| wshsh4 | Flagged | open | 19 | 11 | 2 | 2027-01-02T07:34:38Z |
| wshsh5 | Flagged | open | 14 | 13 | 4 | 2027-01-02T06:21:36Z |
| wshsh6 | Flagged | open | 11 | 21 | 4 | 2027-01-02T06:53:37Z |
| wshsh8 | Flagged | open | 21 | 18 | 4 | 2027-01-02T10:05:43Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 51 | 1 | 0 | 2027-01-02T09:49:15Z |
| CS-ROC-DT043 | Clear | — | 53 | 0 | 0 | 2027-01-02T09:16:17Z |
| CS-RORDMZ-DT218 | Clear | — | 44 | 0 | 0 | 2027-01-02T09:32:44Z |
| CS-RORDMZ-DT238 | Clear | — | 46 | 0 | 0 | 2027-01-02T10:08:57Z |
| CS-RORDMZ-DT240 | Clear | — | 48 | 1 | 0 | 2027-01-02T09:52:35Z |
| CS-RORDMZ-DT242 | Clear | — | 42 | 0 | 0 | 2027-01-02T09:56:32Z |
| CS-RORDMZ-DT244 | Clear | — | 53 | 1 | 0 | 2027-01-02T09:31:49Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164661534842](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534842) | 2027-01-01T18:38:53Z | 4 | success |
| [164661534844](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534844) | 2027-01-01T18:48:14Z | 4 | success |
| [164744121462](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164744121462) | 2027-01-01T21:28:16Z | 4 | success |
| [164821948864](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164821948864) | 2027-01-02T01:34:01Z | 4 | success |
| [164924111790](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164924111790) | 2027-01-02T06:21:39Z | 5 | failure |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164924111905](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164924111905) | 2027-01-02T05:58:46Z | 5 | success |
| [164948351252](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164948351252) | 2027-01-02T07:25:06Z | 6 | success |
| [164975323168](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323168) | 2027-01-02T08:40:39Z | 5 | failure |
| [164975323434](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323434) | 2027-01-02T08:55:45Z | 5 | success |
| [164975323392](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323392) | 2027-01-02T10:30:41Z | 5 | failure |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164975323283](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323283) | 2027-01-02T08:44:47Z | 12 | success |
| [164975323418](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323418) | 2027-01-02T09:02:34Z | 11 | success |
| [164975323430](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323430) | 2027-01-02T09:09:34Z | 12 | success |
| [164975323624](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323624) | 2027-01-02T09:37:07Z | 11 | success |
| [164975323715](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323715) | 2027-01-02T10:09:20Z | 11 | failure |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164975323387](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323387) | 2027-01-02T09:01:21Z | 7 | success |
| [164975323506](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323506) | 2027-01-02T09:04:12Z | 6 | success |
| [164975323424](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323424) | 2027-01-02T09:16:19Z | 6 | success |
| [164975323468](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323468) | 2027-01-02T09:20:14Z | 7 | success |
| [164975323676](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323676) | 2027-01-02T09:34:20Z | 7 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164821948727](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164821948727) | 2027-01-02T01:13:49Z | 22 | failure |
| [164908768971](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164908768971) | 2027-01-02T06:03:57Z | 23 | failure |
| [164941034202](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164941034202) | 2027-01-02T06:59:31Z | 22 | cancelled |
| [164953543278](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164953543278) | 2027-01-02T07:35:50Z | 22 | cancelled |
| [164975323382](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323382) | 2027-01-02T10:45:14Z | 24 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164661534920](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164661534920) | 2027-01-01T18:49:08Z | 13 | success |
| [164744121141](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164744121141) | 2027-01-01T22:03:39Z | 13 | cancelled |
| [164821948851](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164821948851) | 2027-01-02T02:42:58Z | 12 | failure |
| [164947309232](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164947309232) | 2027-01-02T07:15:44Z | 13 | cancelled |
| [164975323334](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323334) | 2027-01-02T08:47:01Z | 13 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164215900198](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900198) | 2026-12-31T20:43:42Z | 8 | success |
| [164215900882](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215900882) | 2026-12-31T20:47:20Z | 8 | success |
| [164215901049](https://github.com/ROCm/TheRock/actions/runs/53022188042/job/164215901049) | 2026-12-31T21:20:15Z | 8 | failure |
| [164365821652](https://github.com/ROCm/TheRock/actions/runs/52995116726/job/164365821652) | 2027-01-01T03:40:54Z | 7 | failure |
| [164427337034](https://github.com/ROCm/TheRock/actions/runs/53090847148/job/164427337034) | 2027-01-01T07:15:16Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164658638323](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658638323) | 2027-01-01T17:57:23Z | 17 | failure |
| [164658639179](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658639179) | 2027-01-01T19:00:43Z | 13 | failure |
| [164821948856](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164821948856) | 2027-01-02T01:12:50Z | 13 | failure |
| [164924719022](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164924719022) | 2027-01-02T06:23:12Z | 17 | failure |
| [164947310095](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164947310095) | 2027-01-02T07:18:52Z | 13 | cancelled |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164821949143](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164821949143) | 2027-01-02T01:04:08Z | 11 | success |
| [164821949386](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164821949386) | 2027-01-02T01:28:28Z | 11 | success |
| [164908767732](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164908767732) | 2027-01-02T05:31:58Z | 11 | failure |
| [164924585842](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164924585842) | 2027-01-02T06:52:27Z | 10 | failure |
| [164958553159](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164958553159) | 2027-01-02T08:51:16Z | 11 | cancelled |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164924585662](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164924585662) | 2027-01-02T06:49:21Z | 5 | success |
| [164975323496](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323496) | 2027-01-02T08:56:02Z | 5 | success |
| [164975323377](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323377) | 2027-01-02T09:27:43Z | 5 | failure |
| [164975323643](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323643) | 2027-01-02T09:36:44Z | 4 | success |
| [164975323463](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323463) | 2027-01-02T09:44:57Z | 5 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164821948921](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164821948921) | 2027-01-02T00:43:21Z | 11 | success |
| [164821948860](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164821948860) | 2027-01-02T00:46:23Z | 11 | success |
| [164821949310](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164821949310) | 2027-01-02T01:23:19Z | 11 | failure |
| [164908769255](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164908769255) | 2027-01-02T07:03:05Z | 12 | failure |
| [164948351598](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164948351598) | 2027-01-02T07:34:38Z | 11 | cancelled |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164572213533](https://github.com/ROCm/TheRock/actions/runs/53103461302/job/164572213533) | 2027-01-01T14:04:01Z | 12 | cancelled |
| [164581605327](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164581605327) | 2027-01-01T14:41:35Z | 13 | failure |
| [164658638464](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658638464) | 2027-01-01T19:27:37Z | 14 | failure |
| [164821949153](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164821949153) | 2027-01-02T01:43:02Z | 13 | failure |
| [164924111953](https://github.com/ROCm/TheRock/actions/runs/53140832301/job/164924111953) | 2027-01-02T06:21:36Z | 13 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164658638523](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164658638523) | 2027-01-01T19:28:29Z | 21 | failure |
| [164744121523](https://github.com/ROCm/TheRock/actions/runs/53156806785/job/164744121523) | 2027-01-01T21:42:38Z | 20 | failure |
| [164821949042](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164821949042) | 2027-01-02T00:58:15Z | 21 | success |
| [164821949265](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164821949265) | 2027-01-02T02:02:32Z | 20 | failure |
| [164924585785](https://github.com/ROCm/TheRock/actions/runs/53162727360/job/164924585785) | 2027-01-02T06:53:37Z | 21 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [164821948830](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164821948830) | 2027-01-02T02:43:34Z | 17 | failure |
| [164908769116](https://github.com/ROCm/TheRock/actions/runs/53217104888/job/164908769116) | 2027-01-02T07:03:15Z | 18 | failure |
| [164972119098](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164972119098) | 2027-01-02T08:27:34Z | 18 | success |
| [164975323014](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323014) | 2027-01-02T09:31:41Z | 18 | failure |
| [164975323735](https://github.com/ROCm/TheRock/actions/runs/53263984533/job/164975323735) | 2027-01-02T10:05:43Z | 17 | failure |

</details>

[Run 306](https://github.com/auppari81/slow-machine-detector/actions/runs/53313993432) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
