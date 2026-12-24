# Slow test machine status

Generated 2026-12-24T18:42:30Z

**14 flagged** · 7 clear · 7 stale · 0 with insufficient data

**1,113 distinct checks in 48 h.** Latest completion 2026-12-24T17:23:46Z. This poll removed 0 repeated job IDs and 42 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 47 | 4 | 0 | 2026-12-24T16:44:44Z |
| wshctr-halobox-b13-01 | Flagged | open | 73 | 5 | 0 | 2026-12-24T16:33:58Z |
| wshctr-halobox-b48-05 | Flagged | open | 23 | 11 | 4 | 2026-12-24T16:55:12Z |
| wshsh1 | Flagged | open | 46 | 6 | 0 | 2026-12-24T16:01:40Z |
| wshsh11 | Flagged | open | 29 | 23 | 4 | 2026-12-24T16:41:56Z |
| wshsh14 | Flagged | open | 29 | 12 | 3 | 2026-12-24T17:19:46Z |
| wshsh15 | Flagged | open | 28 | 8 | 2 | 2026-12-24T16:22:38Z |
| wshsh16 | Flagged | open | 28 | 13 | 2 | 2026-12-24T17:23:46Z |
| wshsh2 | Flagged | open | 22 | 11 | 4 | 2026-12-24T17:20:00Z |
| wshsh3 | Flagged | open | 19 | 6 | 1 | 2026-12-24T16:39:09Z |
| wshsh4 | Flagged | open | 32 | 11 | 3 | 2026-12-24T16:54:52Z |
| wshsh5 | Flagged | open | 31 | 12 | 2 | 2026-12-24T17:19:50Z |
| wshsh6 | Flagged | open | 35 | 20 | 3 | 2026-12-24T16:20:44Z |
| wshsh8 | Flagged | open | 26 | 18 | 1 | 2026-12-24T16:02:35Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 83 | 0 | 0 | 2026-12-24T16:01:16Z |
| CS-ROC-DT043 | Clear | — | 84 | 0 | 1 | 2026-12-24T16:33:31Z |
| CS-RORDMZ-DT218 | Clear | — | 93 | 1 | 0 | 2026-12-24T16:25:53Z |
| CS-RORDMZ-DT238 | Clear | — | 91 | 0 | 0 | 2026-12-24T16:05:58Z |
| CS-RORDMZ-DT240 | Clear | — | 102 | 1 | 0 | 2026-12-24T16:46:06Z |
| CS-RORDMZ-DT242 | Clear | — | 102 | 0 | 0 | 2026-12-24T16:38:58Z |
| CS-RORDMZ-DT244 | Clear | — | 90 | 0 | 0 | 2026-12-24T16:31:21Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159468678813](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468678813) | 2026-12-24T14:20:30Z | 4 | success |
| [159529265223](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265223) | 2026-12-24T15:19:24Z | 5 | success |
| [159529265740](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265740) | 2026-12-24T15:47:33Z | 4 | success |
| [159529266923](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529266923) | 2026-12-24T15:53:09Z | 4 | success |
| [159529265247](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265247) | 2026-12-24T16:44:44Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159529266058](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529266058) | 2026-12-24T15:34:52Z | 6 | success |
| [159529266622](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529266622) | 2026-12-24T15:40:19Z | 6 | success |
| [159529266578](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529266578) | 2026-12-24T15:50:46Z | 5 | success |
| [159529267263](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529267263) | 2026-12-24T15:58:49Z | 5 | success |
| [159565473753](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159565473753) | 2026-12-24T16:33:58Z | 5 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159266058268](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266058268) | 2026-12-24T07:26:30Z | 11 | success |
| [159266058935](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266058935) | 2026-12-24T08:28:44Z | 12 | failure |
| [159468678465](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468678465) | 2026-12-24T15:30:38Z | 11 | failure |
| [159529266350](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529266350) | 2026-12-24T16:06:08Z | 12 | failure |
| [159565472581](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159565472581) | 2026-12-24T16:55:12Z | 11 | failure |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159527887463](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159527887463) | 2026-12-24T15:16:37Z | 6 | success |
| [159529265699](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265699) | 2026-12-24T15:26:41Z | 6 | success |
| [159529266187](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529266187) | 2026-12-24T15:49:38Z | 6 | success |
| [159529266929](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529266929) | 2026-12-24T15:52:13Z | 6 | success |
| [159529267318](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529267318) | 2026-12-24T16:01:40Z | 6 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159266059036](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266059036) | 2026-12-24T09:40:00Z | 21 | failure |
| [159412825656](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159412825656) | 2026-12-24T12:19:44Z | 24 | failure |
| [159468677801](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468677801) | 2026-12-24T14:04:26Z | 21 | success |
| [159529265279](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265279) | 2026-12-24T15:51:44Z | 23 | failure |
| [159529267394](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529267394) | 2026-12-24T16:41:56Z | 25 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159179054227](https://github.com/ROCm/TheRock/actions/runs/51414368410/job/159179054227) | 2026-12-24T04:55:01Z | 12 | cancelled |
| [159266058125](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266058125) | 2026-12-24T07:27:34Z | 12 | success |
| [159266059040](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159266059040) | 2026-12-24T09:30:39Z | 12 | failure |
| [159468677942](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468677942) | 2026-12-24T14:01:44Z | 12 | failure |
| [159529265490](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265490) | 2026-12-24T17:19:46Z | 13 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159468677760](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468677760) | 2026-12-24T13:37:03Z | 7 | success |
| [159468678547](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468678547) | 2026-12-24T13:42:45Z | 8 | success |
| [159468678447](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468678447) | 2026-12-24T15:45:31Z | 8 | failure |
| [159529266693](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529266693) | 2026-12-24T15:49:39Z | 8 | success |
| [159529267132](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529267132) | 2026-12-24T16:22:38Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159400340532](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159400340532) | 2026-12-24T11:27:06Z | 13 | cancelled |
| [159403973893](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159403973893) | 2026-12-24T11:46:10Z | 13 | cancelled |
| [159468678181](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468678181) | 2026-12-24T14:01:05Z | 12 | failure |
| [159529265394](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265394) | 2026-12-24T15:20:37Z | 13 | success |
| [159529265702](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265702) | 2026-12-24T17:23:46Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159278886491](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886491) | 2026-12-24T09:13:39Z | 10 | failure |
| [159356725740](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159356725740) | 2026-12-24T10:35:55Z | 11 | failure |
| [159393007595](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159393007595) | 2026-12-24T11:42:33Z | 10 | cancelled |
| [159468678285](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468678285) | 2026-12-24T14:01:45Z | 11 | failure |
| [159529265391](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265391) | 2026-12-24T17:20:00Z | 11 | failure |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159278886397](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886397) | 2026-12-24T08:27:50Z | 5 | success |
| [159468678255](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468678255) | 2026-12-24T13:40:50Z | 6 | success |
| [159468678492](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468678492) | 2026-12-24T14:00:31Z | 6 | success |
| [159529265349](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265349) | 2026-12-24T16:18:42Z | 4 | failure |
| [159565473412](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159565473412) | 2026-12-24T16:39:09Z | 6 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159278886072](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278886072) | 2026-12-24T10:03:48Z | 11 | cancelled |
| [159356726328](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159356726328) | 2026-12-24T11:06:05Z | 11 | cancelled |
| [159468677999](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468677999) | 2026-12-24T14:01:26Z | 11 | failure |
| [159529265003](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265003) | 2026-12-24T16:19:30Z | 11 | failure |
| [159565473179](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159565473179) | 2026-12-24T16:54:52Z | 10 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159356726906](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159356726906) | 2026-12-24T11:06:18Z | 12 | cancelled |
| [159412824978](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159412824978) | 2026-12-24T12:46:49Z | 12 | cancelled |
| [159468678549](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468678549) | 2026-12-24T13:46:19Z | 12 | success |
| [159468678870](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468678870) | 2026-12-24T14:49:25Z | 13 | failure |
| [159529265507](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265507) | 2026-12-24T17:19:50Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159359401369](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159359401369) | 2026-12-24T11:05:07Z | 23 | cancelled |
| [159393007003](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159393007003) | 2026-12-24T11:42:47Z | 21 | cancelled |
| [159446724870](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159446724870) | 2026-12-24T13:22:57Z | 20 | failure |
| [159468678187](https://github.com/ROCm/TheRock/actions/runs/51583633845/job/159468678187) | 2026-12-24T14:02:26Z | 20 | failure |
| [159529264903](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529264903) | 2026-12-24T16:20:44Z | 20 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [159278885145](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159278885145) | 2026-12-24T08:23:25Z | 18 | success |
| [159356726423](https://github.com/ROCm/TheRock/actions/runs/51512947073/job/159356726423) | 2026-12-24T11:06:23Z | 17 | cancelled |
| [159392430247](https://github.com/ROCm/TheRock/actions/runs/51523403154/job/159392430247) | 2026-12-24T11:20:09Z | 17 | cancelled |
| [159529265120](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529265120) | 2026-12-24T15:28:55Z | 19 | success |
| [159529266295](https://github.com/ROCm/TheRock/actions/runs/51591085875/job/159529266295) | 2026-12-24T16:02:35Z | 18 | failure |

</details>

[Run 171](https://github.com/auppari81/slow-machine-detector/actions/runs/51644911993) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
