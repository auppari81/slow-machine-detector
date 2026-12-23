# Slow test machine status

Generated 2026-12-23T22:34:06Z

**14 flagged** · 7 clear · 7 stale · 0 with insufficient data

**855 distinct checks in 48 h.** Latest completion 2026-12-23T21:00:36Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 33 | 3 | 1 | 2026-12-23T20:59:27Z |
| wshctr-halobox-b13-01 | Flagged | open | 60 | 5 | 2 | 2026-12-23T20:58:17Z |
| wshctr-halobox-b48-05 | Flagged | open | 25 | 11 | 1 | 2026-12-23T17:26:49Z |
| wshsh1 | Flagged | open | 12 | 6 | 0 | 2026-12-23T21:00:03Z |
| wshsh11 | Flagged | open | 22 | 21 | 3 | 2026-12-23T11:57:16Z |
| wshsh14 | Flagged | open | 26 | 13 | 1 | 2026-12-23T17:12:20Z |
| wshsh15 | Flagged | open | 29 | 7 | 3 | 2026-12-23T18:07:41Z |
| wshsh16 | Flagged | open | 28 | 13 | 4 | 2026-12-23T17:21:25Z |
| wshsh2 | Flagged | open | 22 | 11 | 2 | 2026-12-23T16:06:56Z |
| wshsh3 | Flagged | open | 11 | 11 | 1 | 2026-12-23T21:00:08Z |
| wshsh4 | Flagged | open | 24 | 11 | 0 | 2026-12-23T21:00:04Z |
| wshsh5 | Flagged | open | 25 | 12 | 1 | 2026-12-23T18:44:13Z |
| wshsh6 | Flagged | open | 26 | 20 | 0 | 2026-12-23T21:00:36Z |
| wshsh8 | Flagged | open | 22 | 17 | 3 | 2026-12-23T17:01:44Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 65 | 0 | 0 | 2026-12-23T20:59:55Z |
| CS-ROC-DT043 | Clear | — | 67 | 1 | 1 | 2026-12-23T20:58:49Z |
| CS-RORDMZ-DT218 | Clear | — | 69 | 1 | 0 | 2026-12-23T20:59:37Z |
| CS-RORDMZ-DT238 | Clear | — | 63 | 0 | 0 | 2026-12-23T20:59:48Z |
| CS-RORDMZ-DT240 | Clear | — | 77 | 0 | 0 | 2026-12-23T20:58:57Z |
| CS-RORDMZ-DT242 | Clear | — | 80 | 0 | 0 | 2026-12-23T20:59:53Z |
| CS-RORDMZ-DT244 | Clear | — | 69 | 0 | 0 | 2026-12-23T20:59:53Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158439775181](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158439775181) | 2026-12-23T10:34:20Z | 3 | success |
| [158475818959](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158475818959) | 2026-12-23T10:55:52Z | 3 | success |
| [158722770149](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722770149) | 2026-12-23T16:32:23Z | 3 | failure |
| [158722771654](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722771654) | 2026-12-23T17:13:29Z | 3 | success |
| [158936269885](https://github.com/ROCm/TheRock/actions/runs/51423693483/job/158936269885) | 2026-12-23T20:59:27Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158416880138](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158416880138) | 2026-12-23T09:12:34Z | 5 | failure |
| [158475819792](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158475819792) | 2026-12-23T11:40:39Z | 5 | failure |
| [158722771735](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722771735) | 2026-12-23T16:57:33Z | 5 | success |
| [158722772465](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722772465) | 2026-12-23T17:06:54Z | 5 | success |
| [158936270156](https://github.com/ROCm/TheRock/actions/runs/51423693483/job/158936270156) | 2026-12-23T20:58:17Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158239238760](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239238760) | 2026-12-23T04:31:09Z | 11 | success |
| [158285240210](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158285240210) | 2026-12-23T05:04:40Z | 11 | failure |
| [158389885063](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158389885063) | 2026-12-23T07:26:23Z | 12 | success |
| [158389885626](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158389885626) | 2026-12-23T08:46:24Z | 11 | cancelled |
| [158722771965](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722771965) | 2026-12-23T17:26:49Z | 10 | success |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158722772007](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722772007) | 2026-12-23T16:54:45Z | 5 | success |
| [158722771710](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722771710) | 2026-12-23T16:59:19Z | 6 | success |
| [158722772475](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722772475) | 2026-12-23T17:07:08Z | 5 | success |
| [158936269295](https://github.com/ROCm/TheRock/actions/runs/51423693483/job/158936269295) | 2026-12-23T20:55:14Z | 6 | success |
| [158936270718](https://github.com/ROCm/TheRock/actions/runs/51423693483/job/158936270718) | 2026-12-23T21:00:03Z | 6 | cancelled |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158389885366](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158389885366) | 2026-12-23T07:28:10Z | 21 | success |
| [158389885669](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158389885669) | 2026-12-23T08:32:21Z | 21 | failure |
| [158416879881](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158416879881) | 2026-12-23T08:42:37Z | 21 | success |
| [158416880506](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158416880506) | 2026-12-23T09:16:53Z | 21 | failure |
| [158475819887](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158475819887) | 2026-12-23T11:57:16Z | 21 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158346441713](https://github.com/ROCm/TheRock/actions/runs/51144269640/job/158346441713) | 2026-12-23T06:38:40Z | 13 | failure |
| [158389885106](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158389885106) | 2026-12-23T08:46:38Z | 13 | cancelled |
| [158722770547](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722770547) | 2026-12-23T16:31:34Z | 12 | success |
| [158722770768](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722770768) | 2026-12-23T16:45:05Z | 12 | success |
| [158722771732](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722771732) | 2026-12-23T17:12:20Z | 16 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158416879505](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158416879505) | 2026-12-23T08:23:02Z | 7 | success |
| [158416879552](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158416879552) | 2026-12-23T08:56:17Z | 7 | failure |
| [158475819560](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158475819560) | 2026-12-23T11:36:46Z | 7 | failure |
| [158538432718](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158538432718) | 2026-12-23T12:35:58Z | 7 | cancelled |
| [158722771018](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722771018) | 2026-12-23T18:07:41Z | 7 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158416880307](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158416880307) | 2026-12-23T09:16:18Z | 13 | failure |
| [158475820130](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158475820130) | 2026-12-23T13:31:48Z | 12 | failure |
| [158722770404](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722770404) | 2026-12-23T16:38:08Z | 12 | failure |
| [158722771606](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722771606) | 2026-12-23T16:48:01Z | 13 | success |
| [158722771741](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722771741) | 2026-12-23T17:21:25Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158239236460](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239236460) | 2026-12-23T03:37:54Z | 11 | failure |
| [158239238201](https://github.com/ROCm/TheRock/actions/runs/51205242876/job/158239238201) | 2026-12-23T05:41:00Z | 11 | failure |
| [158389885229](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158389885229) | 2026-12-23T07:26:17Z | 11 | success |
| [158389885422](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158389885422) | 2026-12-23T08:46:33Z | 11 | cancelled |
| [158722770400](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722770400) | 2026-12-23T16:06:56Z | 14 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [157653857866](https://github.com/ROCm/TheRock/actions/runs/51013462097/job/157653857866) | 2026-12-22T13:34:31Z | 11 | cancelled |
| [157733075583](https://github.com/ROCm/TheRock/actions/runs/51000196052/job/157733075583) | 2026-12-22T14:58:36Z | 11 | cancelled |
| [157794514626](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794514626) | 2026-12-22T15:59:10Z | 11 | success |
| [157794517433](https://github.com/ROCm/TheRock/actions/runs/51039479735/job/157794517433) | 2026-12-22T16:51:03Z | 11 | failure |
| [158936269768](https://github.com/ROCm/TheRock/actions/runs/51423693483/job/158936269768) | 2026-12-23T21:00:08Z | 10 | cancelled |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158389885554](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158389885554) | 2026-12-23T07:58:13Z | 10 | success |
| [158389886061](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158389886061) | 2026-12-23T08:12:04Z | 11 | success |
| [158416879487](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158416879487) | 2026-12-23T08:19:18Z | 11 | success |
| [158416879453](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158416879453) | 2026-12-23T09:43:21Z | 11 | cancelled |
| [158936270730](https://github.com/ROCm/TheRock/actions/runs/51423693483/job/158936270730) | 2026-12-23T21:00:04Z | 11 | cancelled |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158388038504](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158388038504) | 2026-12-23T07:23:26Z | 12 | success |
| [158389885450](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158389885450) | 2026-12-23T08:46:41Z | 13 | cancelled |
| [158439774740](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158439774740) | 2026-12-23T11:19:05Z | 13 | cancelled |
| [158722770962](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722770962) | 2026-12-23T16:40:53Z | 12 | success |
| [158722771570](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722771570) | 2026-12-23T18:44:13Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158389885196](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158389885196) | 2026-12-23T07:30:13Z | 21 | success |
| [158389885811](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158389885811) | 2026-12-23T08:47:10Z | 19 | cancelled |
| [158716847784](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158716847784) | 2026-12-23T16:20:48Z | 20 | success |
| [158722772105](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722772105) | 2026-12-23T17:00:57Z | 20 | success |
| [158936270132](https://github.com/ROCm/TheRock/actions/runs/51423693483/job/158936270132) | 2026-12-23T21:00:36Z | 22 | cancelled |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158389885998](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158389885998) | 2026-12-23T08:27:02Z | 17 | failure |
| [158416880032](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158416880032) | 2026-12-23T08:39:56Z | 17 | success |
| [158416880418](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158416880418) | 2026-12-23T09:14:00Z | 20 | failure |
| [158722770763](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722770763) | 2026-12-23T16:37:39Z | 18 | success |
| [158722771371](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722771371) | 2026-12-23T17:01:44Z | 16 | failure |

</details>

[Run 158](https://github.com/auppari81/slow-machine-detector/actions/runs/51454190915) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
