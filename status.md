# Slow test machine status

Generated 2026-12-24T00:43:09Z

**14 flagged** · 7 clear · 7 stale · 0 with insufficient data

**1,039 distinct checks in 48 h.** Latest completion 2026-12-23T23:30:47Z. This poll removed 0 repeated job IDs and 55 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 43 | 4 | 0 | 2026-12-23T21:49:47Z |
| wshctr-halobox-b13-01 | Flagged | open | 69 | 5 | 1 | 2026-12-23T22:35:47Z |
| wshctr-halobox-b48-05 | Flagged | open | 28 | 11 | 2 | 2026-12-23T22:29:02Z |
| wshsh1 | Flagged | open | 26 | 6 | 0 | 2026-12-23T21:35:22Z |
| wshsh11 | Flagged | open | 25 | 22 | 4 | 2026-12-23T21:51:16Z |
| wshsh14 | Flagged | open | 32 | 12 | 1 | 2026-12-23T21:41:25Z |
| wshsh15 | Flagged | open | 31 | 7 | 3 | 2026-12-23T22:23:53Z |
| wshsh16 | Flagged | open | 32 | 12 | 1 | 2026-12-23T23:17:31Z |
| wshsh2 | Flagged | open | 22 | 11 | 2 | 2026-12-23T23:18:50Z |
| wshsh3 | Flagged | open | 16 | 11 | 1 | 2026-12-23T23:12:52Z |
| wshsh4 | Flagged | open | 31 | 11 | 1 | 2026-12-23T22:07:54Z |
| wshsh5 | Flagged | open | 32 | 12 | 3 | 2026-12-23T23:30:47Z |
| wshsh6 | Flagged | open | 30 | 21 | 2 | 2026-12-23T21:48:54Z |
| wshsh8 | Flagged | open | 23 | 16 | 3 | 2026-12-23T23:25:55Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 79 | 0 | 0 | 2026-12-23T21:41:52Z |
| CS-ROC-DT043 | Clear | — | 77 | 1 | 0 | 2026-12-23T21:39:35Z |
| CS-RORDMZ-DT218 | Clear | — | 83 | 1 | 0 | 2026-12-23T21:39:36Z |
| CS-RORDMZ-DT238 | Clear | — | 83 | 0 | 0 | 2026-12-23T22:59:41Z |
| CS-RORDMZ-DT240 | Clear | — | 92 | 0 | 0 | 2026-12-23T22:41:14Z |
| CS-RORDMZ-DT242 | Clear | — | 99 | 0 | 0 | 2026-12-23T23:04:15Z |
| CS-RORDMZ-DT244 | Clear | — | 86 | 0 | 0 | 2026-12-23T21:46:09Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158912899525](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912899525) | 2026-12-23T20:48:11Z | 4 | success |
| [158936269885](https://github.com/ROCm/TheRock/actions/runs/51423693483/job/158936269885) | 2026-12-23T20:59:27Z | 4 | success |
| [158944793671](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793671) | 2026-12-23T21:23:56Z | 3 | success |
| [158944794628](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794628) | 2026-12-23T21:33:07Z | 4 | success |
| [158944794936](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794936) | 2026-12-23T21:49:47Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158912898670](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912898670) | 2026-12-23T20:34:22Z | 5 | success |
| [158912899984](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912899984) | 2026-12-23T20:51:01Z | 5 | success |
| [158936270156](https://github.com/ROCm/TheRock/actions/runs/51423693483/job/158936270156) | 2026-12-23T20:58:17Z | 5 | success |
| [158944793988](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793988) | 2026-12-23T21:03:46Z | 5 | success |
| [158944794050](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794050) | 2026-12-23T22:35:47Z | 6 | failure |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158788623363](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158788623363) | 2026-12-23T17:33:43Z | 11 | success |
| [158788623904](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158788623904) | 2026-12-23T17:36:56Z | 12 | success |
| [158788624271](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158788624271) | 2026-12-23T19:39:04Z | 11 | failure |
| [158912898697](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912898697) | 2026-12-23T20:26:49Z | 11 | success |
| [158912899102](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912899102) | 2026-12-23T22:29:02Z | 11 | failure |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158936270718](https://github.com/ROCm/TheRock/actions/runs/51423693483/job/158936270718) | 2026-12-23T21:00:03Z | 6 | cancelled |
| [158944793926](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793926) | 2026-12-23T21:06:04Z | 6 | success |
| [158944793539](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793539) | 2026-12-23T21:22:57Z | 6 | success |
| [158944794458](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794458) | 2026-12-23T21:30:28Z | 6 | success |
| [158944794900](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794900) | 2026-12-23T21:35:22Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158475819887](https://github.com/ROCm/TheRock/actions/runs/51270833416/job/158475819887) | 2026-12-23T11:57:16Z | 21 | failure |
| [158788625092](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158788625092) | 2026-12-23T18:25:51Z | 22 | failure |
| [158865885562](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158865885562) | 2026-12-23T19:10:36Z | 21 | success |
| [158865886453](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158865886453) | 2026-12-23T21:15:58Z | 23 | failure |
| [158944793743](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793743) | 2026-12-23T21:51:16Z | 22 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158865887583](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158865887583) | 2026-12-23T19:49:17Z | 12 | success |
| [158912898277](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912898277) | 2026-12-23T20:18:21Z | 12 | success |
| [158912899008](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912899008) | 2026-12-23T20:35:52Z | 12 | success |
| [158912899317](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912899317) | 2026-12-23T21:11:02Z | 13 | failure |
| [158944794264](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794264) | 2026-12-23T21:41:25Z | 16 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158538432718](https://github.com/ROCm/TheRock/actions/runs/51262835253/job/158538432718) | 2026-12-23T12:35:58Z | 7 | cancelled |
| [158722771018](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722771018) | 2026-12-23T18:07:41Z | 7 | failure |
| [158865886320](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158865886320) | 2026-12-23T21:09:06Z | 7 | failure |
| [158944793647](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793647) | 2026-12-23T21:20:11Z | 7 | success |
| [158944794481](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794481) | 2026-12-23T22:23:53Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158788624932](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158788624932) | 2026-12-23T17:54:47Z | 12 | success |
| [158865886624](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158865886624) | 2026-12-23T19:18:52Z | 12 | success |
| [158865887102](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158865887102) | 2026-12-23T19:24:36Z | 12 | success |
| [158865886918](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158865886918) | 2026-12-23T21:12:58Z | 12 | success |
| [158944793879](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793879) | 2026-12-23T23:17:31Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158722770400](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722770400) | 2026-12-23T16:06:56Z | 14 | success |
| [158788622670](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158788622670) | 2026-12-23T18:18:34Z | 10 | failure |
| [158865886305](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158865886305) | 2026-12-23T21:08:43Z | 11 | failure |
| [158944794272](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794272) | 2026-12-23T21:15:48Z | 11 | success |
| [158944793836](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793836) | 2026-12-23T23:18:50Z | 11 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158912898059](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912898059) | 2026-12-23T20:41:02Z | 11 | success |
| [158912899611](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912899611) | 2026-12-23T20:46:02Z | 10 | success |
| [158936269768](https://github.com/ROCm/TheRock/actions/runs/51423693483/job/158936269768) | 2026-12-23T21:00:08Z | 10 | cancelled |
| [158944792556](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944792556) | 2026-12-23T21:07:04Z | 11 | success |
| [158944793502](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793502) | 2026-12-23T23:12:52Z | 11 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158936270730](https://github.com/ROCm/TheRock/actions/runs/51423693483/job/158936270730) | 2026-12-23T21:00:04Z | 11 | cancelled |
| [158944793273](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793273) | 2026-12-23T21:11:04Z | 10 | success |
| [158944793989](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793989) | 2026-12-23T21:16:23Z | 11 | success |
| [158944793871](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793871) | 2026-12-23T21:31:30Z | 11 | success |
| [158944794950](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794950) | 2026-12-23T22:07:54Z | 10 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158912898874](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912898874) | 2026-12-23T20:29:28Z | 12 | success |
| [158912899558](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912899558) | 2026-12-23T21:02:57Z | 16 | failure |
| [158944793719](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793719) | 2026-12-23T21:18:25Z | 12 | success |
| [158944794503](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794503) | 2026-12-23T21:52:27Z | 12 | failure |
| [158996953615](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158996953615) | 2026-12-23T23:30:47Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158865887364](https://github.com/ROCm/TheRock/actions/runs/51351882642/job/158865887364) | 2026-12-23T19:55:50Z | 21 | failure |
| [158912898754](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912898754) | 2026-12-23T20:50:43Z | 21 | success |
| [158936270132](https://github.com/ROCm/TheRock/actions/runs/51423693483/job/158936270132) | 2026-12-23T21:00:36Z | 22 | cancelled |
| [158944792546](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944792546) | 2026-12-23T21:13:16Z | 20 | success |
| [158944793782](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793782) | 2026-12-23T21:48:54Z | 21 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [158722771371](https://github.com/ROCm/TheRock/actions/runs/51359033690/job/158722771371) | 2026-12-23T17:01:44Z | 16 | failure |
| [158788622577](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158788622577) | 2026-12-23T17:46:58Z | 17 | success |
| [158912898692](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/158912898692) | 2026-12-23T21:17:31Z | 16 | failure |
| [158944793987](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944793987) | 2026-12-23T21:21:41Z | 16 | success |
| [158944794401](https://github.com/ROCm/TheRock/actions/runs/51376073509/job/158944794401) | 2026-12-23T23:25:55Z | 17 | failure |

</details>

[Run 159](https://github.com/auppari81/slow-machine-detector/actions/runs/51474030594) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
