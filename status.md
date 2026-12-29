# Slow test machine status

Generated 2026-12-29T08:48:27Z

**13 flagged** · 7 clear · 8 stale · 0 with insufficient data

**425 distinct checks in 48 h.** Latest completion 2026-12-29T07:19:58Z. This poll removed 0 repeated job IDs and 0 rerun copies from combined history.

A current assessment needs 2 timed checks in the past 48 hours. A median of at least 2 s flags the machine. The median and failures use up to the last 5 jobs. A gap over 48 hours starts a new sample. An open incident stays open until fresh evidence clears it.

| Machine | Condition | Incident | Checks in 48 h | Last median (s) | Failures in sample | Last seen (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| wshctr-halo-b46-08 | Flagged | open | 18 | 4 | 0 | 2026-12-29T07:16:11Z |
| wshctr-halobox-b48-05 | Flagged | open | 13 | 11 | 2 | 2026-12-29T07:15:21Z |
| wshsh1 | Flagged | open | 33 | 6 | 0 | 2026-12-29T06:49:30Z |
| wshsh11 | Flagged | open | 9 | 22 | 1 | 2026-12-28T21:38:20Z |
| wshsh14 | Flagged | open | 13 | 13 | 1 | 2026-12-29T06:54:05Z |
| wshsh15 | Flagged | open | 7 | 8 | 2 | 2026-12-28T22:03:39Z |
| wshsh16 | Flagged | open | 14 | 13 | 4 | 2026-12-29T06:46:41Z |
| wshsh2 | Flagged | open | 11 | 11 | 3 | 2026-12-29T06:49:53Z |
| wshsh3 | Flagged | open | 17 | 3 | 1 | 2026-12-29T06:50:43Z |
| wshsh4 | Flagged | open | 12 | 11 | 4 | 2026-12-28T21:48:39Z |
| wshsh5 | Flagged | open | 18 | 13 | 5 | 2026-12-29T07:19:58Z |
| wshsh6 | Flagged | open | 11 | 20 | 5 | 2026-12-29T06:47:53Z |
| wshsh8 | Flagged | open | 12 | 18 | 1 | 2026-12-29T02:00:21Z |
| wsh8 | Stale | open | 0 | 19 | 2 | 2026-12-11T08:59:28Z |
| wshctr-halobox-b13-01 | Stale | open | 0 | 5 | 1 | 2026-12-26T10:47:09Z |
| wshshark-strixhalo-11 | Stale | open | 0 | 15.5 | 1 | 2026-12-11T07:13:27Z |
| wshshark-strixhalo-14 | Stale | open | 0 | 12.5 | 1 | 2026-12-11T05:43:13Z |
| wshshark-strixhalo-15 | Stale | open | 0 | 7 | 1 | 2026-12-11T08:52:53Z |
| wshshark-strixhalo-16 | Stale | open | 0 | 12 | 2 | 2026-12-11T08:58:20Z |
| wshshark-strixhalo-2 | Stale | open | 0 | 10.5 | 2 | 2026-12-11T09:07:07Z |
| wshshark-strixhalo-6 | Stale | open | 0 | 19 | 1 | 2026-12-11T09:14:26Z |
| CS-ROC-DT041 | Clear | — | 36 | 0 | 0 | 2026-12-29T06:51:30Z |
| CS-ROC-DT043 | Clear | — | 31 | 1 | 0 | 2026-12-29T06:55:44Z |
| CS-RORDMZ-DT218 | Clear | — | 37 | 0 | 0 | 2026-12-29T06:52:10Z |
| CS-RORDMZ-DT238 | Clear | — | 36 | 0 | 0 | 2026-12-29T06:50:01Z |
| CS-RORDMZ-DT240 | Clear | — | 31 | 0 | 0 | 2026-12-29T06:53:48Z |
| CS-RORDMZ-DT242 | Clear | — | 33 | 0 | 0 | 2026-12-29T06:47:28Z |
| CS-RORDMZ-DT244 | Clear | — | 33 | 1 | 0 | 2026-12-29T06:49:34Z |

Recovered: none

## Current flag evidence

Open the linked jobs and compare the `Driver / GPU sanity check` step with a recent passing job on another runner with the same label. Check which step failed before rerunning a job.

<details>
<summary>wshctr-halo-b46-08</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162281401988](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/162281401988) | 2026-12-29T05:53:30Z | 4 | success |
| [162292963724](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162292963724) | 2026-12-29T06:13:17Z | 5 | success |
| [162294658044](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658044) | 2026-12-29T06:34:08Z | 5 | success |
| [162294658638](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658638) | 2026-12-29T06:46:36Z | 4 | success |
| [162294657075](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294657075) | 2026-12-29T07:16:11Z | 4 | success |

</details>

<details>
<summary>wshctr-halobox-b48-05</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162033352496](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352496) | 2026-12-28T21:19:41Z | 11 | success |
| [162033352941](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352941) | 2026-12-28T21:51:19Z | 11 | success |
| [162132977735](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162132977735) | 2026-12-29T01:19:45Z | 11 | cancelled |
| [162220269275](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/162220269275) | 2026-12-29T03:55:41Z | 12 | failure |
| [162294658110](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658110) | 2026-12-29T07:15:21Z | 11 | failure |

</details>

<details>
<summary>wshsh1</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162220407850](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162220407850) | 2026-12-29T03:49:13Z | 6 | success |
| [162220270529](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/162220270529) | 2026-12-29T04:01:32Z | 6 | success |
| [162294657066](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294657066) | 2026-12-29T06:22:22Z | 6 | success |
| [162294658281](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658281) | 2026-12-29T06:42:13Z | 6 | success |
| [162294658449](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658449) | 2026-12-29T06:49:30Z | 7 | success |

</details>

<details>
<summary>wshsh11</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162007877458](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877458) | 2026-12-28T20:28:49Z | 22 | success |
| [162007878445](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007878445) | 2026-12-28T20:39:48Z | 22 | success |
| [162007879450](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007879450) | 2026-12-28T21:01:23Z | 24 | success |
| [162033352034](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352034) | 2026-12-28T21:21:41Z | 22 | failure |
| [162033352750](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352750) | 2026-12-28T21:38:20Z | 22 | success |

</details>

<details>
<summary>wshsh14</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162005967231](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162005967231) | 2026-12-28T20:16:24Z | 13 | success |
| [162007877576](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877576) | 2026-12-28T21:19:56Z | 12 | failure |
| [162033352856](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352856) | 2026-12-28T21:46:39Z | 12 | success |
| [162294657152](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294657152) | 2026-12-29T06:40:26Z | 13 | success |
| [162294658721](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658721) | 2026-12-29T06:54:05Z | 13 | success |

</details>

<details>
<summary>wshsh15</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161678122591](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/161678122591) | 2026-12-28T11:25:22Z | 8 | success |
| [161907896590](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896590) | 2026-12-28T17:43:43Z | 8 | success |
| [161907897698](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907897698) | 2026-12-28T18:52:03Z | 8 | success |
| [162007877673](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877673) | 2026-12-28T20:49:43Z | 8 | failure |
| [162033350909](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033350909) | 2026-12-28T22:03:39Z | 8 | failure |

</details>

<details>
<summary>wshsh16</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162007877196](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877196) | 2026-12-28T20:31:46Z | 13 | success |
| [162007879048](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007879048) | 2026-12-28T21:34:52Z | 13 | failure |
| [162132976470](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162132976470) | 2026-12-29T00:40:52Z | 13 | failure |
| [162185954952](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162185954952) | 2026-12-29T04:05:20Z | 13 | failure |
| [162294658015](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658015) | 2026-12-29T06:46:41Z | 13 | failure |

</details>

<details>
<summary>wshsh2</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162029884954](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162029884954) | 2026-12-28T21:00:22Z | 15 | success |
| [162033351990](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351990) | 2026-12-28T23:03:50Z | 11 | failure |
| [162261997314](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/162261997314) | 2026-12-29T05:30:44Z | 11 | failure |
| [162294657897](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294657897) | 2026-12-29T06:46:24Z | 11 | failure |
| [162294658840](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658840) | 2026-12-29T06:49:53Z | 11 | success |

</details>

<details>
<summary>wshsh3</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162033352623](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352623) | 2026-12-28T21:28:49Z | 3 | success |
| [162033353191](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033353191) | 2026-12-28T22:01:09Z | 3 | success |
| [162168221212](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162168221212) | 2026-12-29T01:56:01Z | 3 | success |
| [162220066474](https://github.com/ROCm/TheRock/actions/runs/52243887489/job/162220066474) | 2026-12-29T04:10:12Z | 3 | failure |
| [162294658572](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658572) | 2026-12-29T06:50:43Z | 3 | success |

</details>

<details>
<summary>wshsh4</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161907896276](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907896276) | 2026-12-28T17:33:24Z | 11 | failure |
| [161907897457](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907897457) | 2026-12-28T18:06:17Z | 11 | failure |
| [162007877150](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877150) | 2026-12-28T20:49:42Z | 11 | failure |
| [162033351793](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351793) | 2026-12-28T21:09:25Z | 15 | success |
| [162033352524](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352524) | 2026-12-28T21:48:39Z | 11 | failure |

</details>

<details>
<summary>wshsh5</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162033351505](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351505) | 2026-12-28T21:34:07Z | 12 | failure |
| [162033353585](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033353585) | 2026-12-28T22:08:06Z | 13 | failure |
| [162185954784](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162185954784) | 2026-12-29T02:34:38Z | 13 | failure |
| [162294657908](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294657908) | 2026-12-29T06:46:32Z | 14 | failure |
| [162294658013](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658013) | 2026-12-29T07:19:58Z | 13 | failure |

</details>

<details>
<summary>wshsh6</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [161907898378](https://github.com/ROCm/TheRock/actions/runs/52332014217/job/161907898378) | 2026-12-28T18:27:53Z | 20 | failure |
| [162007877047](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877047) | 2026-12-28T20:50:35Z | 20 | failure |
| [162033351632](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351632) | 2026-12-28T23:04:21Z | 22 | failure |
| [162168222238](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162168222238) | 2026-12-29T01:56:27Z | 20 | failure |
| [162294658038](https://github.com/ROCm/TheRock/actions/runs/52452740252/job/162294658038) | 2026-12-29T06:47:53Z | 20 | failure |

</details>

<details>
<summary>wshsh8</summary>

| Job | Finished (UTC) | Sanity step (s) | Job result |
| --- | --- | --- | --- |
| [162007877100](https://github.com/ROCm/TheRock/actions/runs/52364654499/job/162007877100) | 2026-12-28T20:50:18Z | 17 | failure |
| [162033351905](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033351905) | 2026-12-28T21:11:46Z | 18 | success |
| [162033352630](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162033352630) | 2026-12-28T21:46:14Z | 17 | success |
| [162132977328](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162132977328) | 2026-12-29T01:20:07Z | 20 | cancelled |
| [162168223756](https://github.com/ROCm/TheRock/actions/runs/52360426193/job/162168223756) | 2026-12-29T02:00:21Z | 18 | cancelled |

</details>

[Run 242](https://github.com/auppari81/slow-machine-detector/actions/runs/52484772819) · [Code cc15b22](https://github.com/auppari81/slow-machine-detector/commit/cc15b2275f3cc117ab0fb0f7dadbc321b3da3775)
