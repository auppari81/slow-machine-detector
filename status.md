# Slow test machine status

Generated 2026-12-28T14:59:37Z

**13 flagged** · 7 clear · 8 stale · 0 with insufficient data

**175 distinct checks in 48 h.** Latest completion 2026-12-28T13:21:21Z. This poll removed 0 repeated job IDs and 169 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 4 | 4 | 0 | 2026-12-28T07:58:09Z |
| wshctr-halobox-b48-05 | Flagged | open | 3 | 11 | 2 | 2026-12-28T10:53:31Z |
| wshsh1 | Flagged | open | 13 | 7 | 0 | 2026-12-28T13:02:57Z |
| wshsh11 | Flagged | open | 3 | 21 | 1 | 2026-12-28T12:37:18Z |
| wshsh14 | Flagged | open | 6 | 13 | 3 | 2026-12-28T06:14:14Z |
| wshsh15 | Flagged | open | 4 | 8 | 2 | 2026-12-28T11:25:22Z |
| wshsh16 | Flagged | open | 7 | 13 | 3 | 2026-12-28T11:59:08Z |
| wshsh2 | Flagged | open | 4 | 11 | 2 | 2026-12-28T13:21:21Z |
| wshsh3 | Flagged | open | 7 | 3 | 1 | 2026-12-28T10:53:06Z |
| wshsh4 | Flagged | open | 7 | 11 | 1 | 2026-12-28T12:46:00Z |
| wshsh5 | Flagged | open | 7 | 12 | 1 | 2026-12-28T06:53:22Z |
| wshsh6 | Flagged | open | 5 | 20 | 0 | 2026-12-28T12:00:13Z |
| wshsh8 | Flagged | open | 6 | 17 | 1 | 2026-12-28T11:30:11Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshctr-halobox-b13-01 | Stale | open | 0 | 5 | 1 | 2026-12-26T10:47:09Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 14 | 1 | 0 | 2026-12-28T10:28:31Z |
| CS-ROC-DT043 | Clear | — | 15 | 1 | 0 | 2026-12-28T10:35:35Z |
| CS-RORDMZ-DT218 | Clear | — | 16 | 1 | 0 | 2026-12-28T11:01:43Z |
| CS-RORDMZ-DT238 | Clear | — | 15 | 0 | 0 | 2026-12-28T10:59:24Z |
| CS-RORDMZ-DT240 | Clear | — | 10 | 1 | 0 | 2026-12-28T10:30:49Z |
| CS-RORDMZ-DT242 | Clear | — | 17 | 0 | 0 | 2026-12-28T10:30:11Z |
| CS-RORDMZ-DT244 | Clear | — | 12 | 1 | 0 | 2026-12-28T10:34:36Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160530449434](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449434) | 2026-12-26T11:17:06Z | 5 | success |
| [160996693612](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160996693612) | 2026-12-27T07:10:35Z | 4 | success |
| [161099076899](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099076899) | 2026-12-27T11:43:58Z | 4 | success |
| [161483562630](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161483562630) | 2026-12-28T04:05:00Z | 4 | success |
| [161581883101](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161581883101) | 2026-12-28T07:58:09Z | 9 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160528934095](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934095) | 2026-12-26T09:40:50Z | 11 | success |
| [160528934545](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160528934545) | 2026-12-26T09:43:29Z | 12 | success |
| [161099076997](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099076997) | 2026-12-27T11:47:24Z | 11 | failure |
| [161558101135](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161558101135) | 2026-12-28T07:33:35Z | 11 | failure |
| [161593306956](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593306956) | 2026-12-28T10:53:31Z | 11 | cancelled |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161593307191](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593307191) | 2026-12-28T10:09:21Z | 6 | success |
| [161593307311](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593307311) | 2026-12-28T10:21:04Z | 7 | success |
| [161593307712](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593307712) | 2026-12-28T10:32:08Z | 6 | success |
| [161713340546](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161713340546) | 2026-12-28T12:28:07Z | 7 | success |
| [161737862662](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161737862662) | 2026-12-28T13:02:57Z | 7 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160530449073](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449073) | 2026-12-26T10:29:52Z | 21 | success |
| [160530449018](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449018) | 2026-12-26T10:49:52Z | 22 | success |
| [161593307485](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593307485) | 2026-12-28T10:20:26Z | 22 | success |
| [161593307682](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593307682) | 2026-12-28T10:38:27Z | 21 | success |
| [161713340522](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161713340522) | 2026-12-28T12:37:18Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161099076851](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099076851) | 2026-12-27T11:23:51Z | 13 | success |
| [161099077341](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077341) | 2026-12-27T11:37:07Z | 13 | success |
| [161099077670](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077670) | 2026-12-27T12:10:20Z | 12 | failure |
| [161483562898](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161483562898) | 2026-12-28T04:31:09Z | 12 | failure |
| [161524716292](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161524716292) | 2026-12-28T06:14:14Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159996455633](https://github.com/ROCm/TheRock/actions/runs/51744654876/job/159996455633) | 2026-12-25T11:10:08Z | 8 | failure |
| [160997005045](https://github.com/ROCm/TheRock/actions/runs/51913264004/job/160997005045) | 2026-12-27T07:26:18Z | 8 | failure |
| [161593306700](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593306700) | 2026-12-28T10:04:07Z | 8 | success |
| [161593307229](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593307229) | 2026-12-28T10:53:44Z | 8 | cancelled |
| [161678122591](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161678122591) | 2026-12-28T11:25:22Z | 8 | success |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161099077291](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077291) | 2026-12-27T11:32:49Z | 13 | success |
| [161099077522](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077522) | 2026-12-27T11:41:10Z | 13 | success |
| [161099077021](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077021) | 2026-12-27T12:14:26Z | 13 | failure |
| [161593307235](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593307235) | 2026-12-28T10:40:16Z | 13 | failure |
| [161678123423](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161678123423) | 2026-12-28T11:59:08Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160530449025](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160530449025) | 2026-12-26T10:39:32Z | 10 | success |
| [161099076799](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099076799) | 2026-12-27T11:31:39Z | 11 | success |
| [161099077456](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077456) | 2026-12-27T12:08:03Z | 11 | failure |
| [161593307476](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593307476) | 2026-12-28T10:42:27Z | 11 | success |
| [161737860543](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161737860543) | 2026-12-28T13:21:21Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161099077642](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077642) | 2026-12-27T12:05:24Z | 3 | success |
| [161593306248](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593306248) | 2026-12-28T09:08:57Z | 3 | failure |
| [161593306691](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593306691) | 2026-12-28T09:12:16Z | 7 | success |
| [161593306524](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593306524) | 2026-12-28T09:44:58Z | 2 | success |
| [161593307431](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593307431) | 2026-12-28T10:53:06Z | 2 | cancelled |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161593306531](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593306531) | 2026-12-28T09:30:34Z | 11 | failure |
| [161593306834](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593306834) | 2026-12-28T09:39:59Z | 11 | success |
| [161593306954](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593306954) | 2026-12-28T10:20:23Z | 11 | success |
| [161593307706](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593307706) | 2026-12-28T10:33:08Z | 11 | success |
| [161713341506](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161713341506) | 2026-12-28T12:46:00Z | 11 | cancelled |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161048165534](https://github.com/ROCm/TheRock/actions/runs/52072813803/job/161048165534) | 2026-12-27T09:57:58Z | 12 | cancelled |
| [161099077126](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077126) | 2026-12-27T11:19:18Z | 12 | success |
| [161099077216](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077216) | 2026-12-27T11:33:30Z | 13 | success |
| [161099077537](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077537) | 2026-12-27T12:04:00Z | 12 | success |
| [161540348616](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161540348616) | 2026-12-28T06:53:22Z | 13 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [160996693732](https://github.com/ROCm/TheRock/actions/runs/51913248433/job/160996693732) | 2026-12-27T06:30:22Z | 20 | success |
| [161099076903](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099076903) | 2026-12-27T11:54:27Z | 19 | success |
| [161589942024](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161589942024) | 2026-12-28T08:13:04Z | 23 | success |
| [161593307591](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593307591) | 2026-12-28T10:31:41Z | 20 | success |
| [161678124044](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161678124044) | 2026-12-28T12:00:13Z | 20 | cancelled |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161099076900](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099076900) | 2026-12-27T11:26:38Z | 17 | success |
| [161099077133](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077133) | 2026-12-27T11:40:29Z | 17 | success |
| [161099077651](https://github.com/ROCm/TheRock/actions/runs/52091341228/job/161099077651) | 2026-12-27T11:44:01Z | 17 | success |
| [161593308106](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161593308106) | 2026-12-28T10:36:37Z | 18 | success |
| [161678123197](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161678123197) | 2026-12-28T11:30:11Z | 18 | failure |

</details>

[Run 231](https://github.com/auppari81/slow-machine-detector/actions/runs/52318259370) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
