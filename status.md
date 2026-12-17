# Slow test machine status

Generated 2026-12-17T11:50:23Z

**13 flagged** · 7 clear · 7 stale · 0 with insufficient data

**957 distinct checks in 48 h.** Latest completion 2026-12-17T11:06:54Z. This poll removed 0 repeated job IDs and 80 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 51 | 3 | 1 | 2026-12-17T08:26:33Z |
| wshctr-halobox-b13-01 | Flagged | open | 55 | 5 | 5 | 2026-12-17T10:32:50Z |
| wshctr-halobox-b48-05 | Flagged | open | 31 | 11 | 3 | 2026-12-17T04:54:24Z |
| wshsh11 | Flagged | open | 34 | 20 | 2 | 2026-12-17T08:19:01Z |
| wshsh14 | Flagged | open | 23 | 12 | 4 | 2026-12-17T09:54:49Z |
| wshsh15 | Flagged | open | 26 | 8 | 2 | 2026-12-17T05:07:53Z |
| wshsh16 | Flagged | open | 28 | 12 | 2 | 2026-12-17T07:57:07Z |
| wshsh2 | Flagged | open | 32 | 10 | 2 | 2026-12-17T04:50:01Z |
| wshsh3 | Flagged | open | 28 | 11 | 3 | 2026-12-17T08:16:26Z |
| wshsh4 | Flagged | open | 32 | 11 | 4 | 2026-12-17T11:03:32Z |
| wshsh5 | Flagged | open | 23 | 12 | 4 | 2026-12-17T11:06:54Z |
| wshsh6 | Flagged | open | 26 | 19 | 4 | 2026-12-17T05:26:53Z |
| wshsh8 | Flagged | open | 22 | 17 | 2 | 2026-12-17T05:30:11Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 66 | 1 | 0 | 2026-12-17T10:41:19Z |
| CS-ROC-DT043 | Clear | — | 75 | 1 | 0 | 2026-12-17T07:54:07Z |
| CS-RORDMZ-DT218 | Clear | — | 86 | 1 | 0 | 2026-12-17T05:04:20Z |
| CS-RORDMZ-DT238 | Clear | — | 73 | 0 | 0 | 2026-12-17T07:28:20Z |
| CS-RORDMZ-DT240 | Clear | — | 83 | 1 | 0 | 2026-12-17T10:34:38Z |
| CS-RORDMZ-DT242 | Clear | — | 82 | 0 | 0 | 2026-12-17T07:54:15Z |
| CS-RORDMZ-DT244 | Clear | — | 81 | 0 | 0 | 2026-12-17T10:49:44Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153917145814](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153917145814) | 2026-12-17T00:36:09Z | 3 | failure |
| [154010431364](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010431364) | 2026-12-17T04:12:02Z | 3 | success |
| [154034865463](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034865463) | 2026-12-17T04:26:07Z | 3 | success |
| [154034865924](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034865924) | 2026-12-17T04:47:41Z | 2 | success |
| [154120489022](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120489022) | 2026-12-17T08:26:33Z | 2 | success |

</details>

<details>
<summary>wshctr-halobox-b13-01</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154034866290](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034866290) | 2026-12-17T04:41:14Z | 6 | failure |
| [154034866617](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034866617) | 2026-12-17T04:45:27Z | 5 | failure |
| [154120487738](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120487738) | 2026-12-17T07:27:51Z | 5 | failure |
| [154120487917](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120487917) | 2026-12-17T07:44:16Z | 5 | failure |
| [154226732378](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154226732378) | 2026-12-17T10:32:50Z | 5 | failure |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153545131729](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153545131729) | 2026-12-16T17:20:37Z | 10 | success |
| [153836770768](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153836770768) | 2026-12-16T22:03:54Z | 11 | success |
| [153837857182](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153837857182) | 2026-12-16T22:39:22Z | 11 | failure |
| [154010430771](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010430771) | 2026-12-17T03:44:37Z | 11 | failure |
| [154010431720](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010431720) | 2026-12-17T04:54:24Z | 10 | failure |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154010430804](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010430804) | 2026-12-17T03:55:08Z | 22 | success |
| [154010432121](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010432121) | 2026-12-17T04:01:51Z | 20 | success |
| [154034745527](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/154034745527) | 2026-12-17T04:39:48Z | 20 | failure |
| [154034866336](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034866336) | 2026-12-17T04:55:57Z | 22 | success |
| [154120488578](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120488578) | 2026-12-17T08:19:01Z | 20 | failure |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153971213632](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153971213632) | 2026-12-17T02:49:32Z | 12 | failure |
| [154010430881](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010430881) | 2026-12-17T03:33:54Z | 13 | success |
| [154010432060](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010432060) | 2026-12-17T04:24:25Z | 12 | failure |
| [154034865528](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034865528) | 2026-12-17T06:27:38Z | 12 | failure |
| [154120489339](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120489339) | 2026-12-17T09:54:49Z | 12 | failure |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154010430971](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010430971) | 2026-12-17T03:19:49Z | 7 | success |
| [154010430865](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010430865) | 2026-12-17T03:52:50Z | 8 | failure |
| [154010432118](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010432118) | 2026-12-17T04:01:25Z | 7 | success |
| [154030849801](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154030849801) | 2026-12-17T04:05:00Z | 8 | success |
| [154034865244](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034865244) | 2026-12-17T05:07:53Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153675381719](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675381719) | 2026-12-16T18:45:27Z | 12 | success |
| [153675383963](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675383963) | 2026-12-16T20:18:49Z | 12 | success |
| [153838217698](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153838217698) | 2026-12-16T22:15:39Z | 12 | success |
| [154034866226](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034866226) | 2026-12-17T05:06:44Z | 12 | failure |
| [154120487345](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120487345) | 2026-12-17T07:57:07Z | 12 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154010430938](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010430938) | 2026-12-17T03:51:09Z | 10 | failure |
| [154010432153](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010432153) | 2026-12-17T03:57:29Z | 10 | success |
| [154010430756](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010430756) | 2026-12-17T04:30:28Z | 10 | failure |
| [154034866001](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034866001) | 2026-12-17T04:43:41Z | 10 | success |
| [154034866515](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034866515) | 2026-12-17T04:50:01Z | 10 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153675382377](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675382377) | 2026-12-16T18:49:01Z | 10 | success |
| [153836770893](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153836770893) | 2026-12-16T21:58:39Z | 11 | success |
| [153837857012](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153837857012) | 2026-12-17T00:02:49Z | 11 | failure |
| [154034866173](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034866173) | 2026-12-17T05:06:10Z | 11 | failure |
| [154120488563](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120488563) | 2026-12-17T08:16:26Z | 11 | failure |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153879518284](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153879518284) | 2026-12-16T23:33:39Z | 14 | failure |
| [153971213963](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153971213963) | 2026-12-17T02:20:28Z | 10 | failure |
| [154010431625](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010431625) | 2026-12-17T05:41:08Z | 11 | failure |
| [154120488658](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120488658) | 2026-12-17T07:56:18Z | 11 | success |
| [154226729805](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154226729805) | 2026-12-17T11:03:32Z | 10 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [154010431813](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010431813) | 2026-12-17T03:50:53Z | 12 | success |
| [154010431999](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010431999) | 2026-12-17T04:24:30Z | 13 | failure |
| [154034865544](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154034865544) | 2026-12-17T06:28:02Z | 12 | failure |
| [154120488774](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154120488774) | 2026-12-17T08:17:13Z | 11 | failure |
| [154226731733](https://github.com/ROCm/TheRock/actions/runs/49960793401/job/154226731733) | 2026-12-17T11:06:54Z | 12 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153528948478](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153528948478) | 2026-12-16T18:25:58Z | 18 | failure |
| [153675383095](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153675383095) | 2026-12-16T19:00:07Z | 19 | failure |
| [153837855515](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153837855515) | 2026-12-16T22:32:15Z | 19 | failure |
| [154010431256](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010431256) | 2026-12-17T03:22:51Z | 19 | success |
| [154010431342](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010431342) | 2026-12-17T05:26:53Z | 18 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [153836768924](https://github.com/ROCm/TheRock/actions/runs/49803938987/job/153836768924) | 2026-12-16T22:04:48Z | 16 | success |
| [153837857511](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153837857511) | 2026-12-16T22:10:46Z | 17 | success |
| [153838218345](https://github.com/ROCm/TheRock/actions/runs/49810215672/job/153838218345) | 2026-12-16T22:29:31Z | 17 | success |
| [153958778056](https://github.com/ROCm/TheRock/actions/runs/49840354734/job/153958778056) | 2026-12-17T03:26:22Z | 21 | failure |
| [154010431238](https://github.com/ROCm/TheRock/actions/runs/49945094028/job/154010431238) | 2026-12-17T05:30:11Z | 17 | failure |

</details>

[Run 57](https://github.com/auppari81/slow-machine-detector/actions/runs/50044673341) · [Code 92c6fe8](https://github.com/auppari81/slow-machine-detector/commit/92c6fe8c4ffc5d23ffcb1636b3b0e35879221d3a)
