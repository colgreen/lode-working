# Redzen setup and retrieval trials

**19 December 2026.** We adopted trial 02 because it recorded a data-loss risk and left the remedy open. We added trial 01’s worked Base64 example. Fresh readers traced findings to the code in both trials. Neither trial measured the benefit over the README alone.

[Revision 2 upgrade](#revision-2-upgrade) · [Setups](#setup-conditions) · [Fresh sessions](#fresh-session-comparison) · [Adoption](#what-redzen-adopted) · [Package README](#the-readme-in-the-nuget-package) · [First answers](#first-answers)

## Revision 2 upgrade

**28 December 2026 · Trial only.** In the separate `lode-working-revision-2-trial` worktree we tested the [Revision 2 candidate](verification.md#revision-2-candidate) on Redzen `edd7e19`. Following the [upgrade guide](../setup.md#updating-the-core), we checked that both installed files matched Revision 1 exactly. Redzen’s startup wording already gave local rules precedence. We kept it.

We copied the pair together. Only `lode-working.md` changed. The licence, source, tests, README, local rules and all 11 project records including the two proposals were byte-identical. Startup reading fell from 17,042 to 14,122 characters (17.1%). All 230 local Markdown links resolved before and after, including 56 heading links. None used a [retired core heading](verification.md#links-across-core-revisions).

We gave three [fresh sessions](revision-2-trials.jsonl) separate tasks in disposable copies with no earlier Redzen history.

- **Upgrade.** Starting with Revision 1, the agent checked the old pair against the guide repository’s tag and independently produced the same 183 files as the manual upgrade. Both trials left just the core unstaged and uncommitted.
- **Overview.** With Revision 2, the reader traced the stream fuzzer to its sampler, explained why `SortUnstable` sorts before shuffling ties and located the [file truncation risk](#fresh-session-comparison) in the constructor. We checked the cited code. The build and test counts in the reply came from the earlier baseline.
- **Recap.** Another reader used only the core and project records. It recognised both plans as proposals and distinguished permission to overwrite from what must survive failure. It described the 19 December setup. Only this repository records the trial.

### Stale descriptions of the README

Five notes still describe the README at [local adoption](#what-redzen-adopted). Between adoption and the upgrade trial only the README changed. Its project map heading survived the rewrite.

| Redzen entry under `memory/` | Earlier description | README at the upgrade trial |
| --- | --- | --- |
| `map.md` | Omits buffers and discrete distributions | Covers both, including a weighted example |
| `io.md` | Names `NonClosingStreamWrapper` | Names `NonClosingStream` |
| `sorting.md` | Lists generic sort classes | Uses `TimSort.Sort` and `IntroSort.Sort` |
| `collections-and-structures.md` | Describes a double-only buffer | Lists `CircularBufferWithStats<T>` |
| `random-and-sampling.md` | Swaps the Xoshiro256+ and ++ descriptions | Omits those two variants |

The discrepancies predate the upgrade. We left the entries intact. A separate Redzen review could date the historical claims while preserving observations that still hold. For example, the buffer’s class comment still says double precision and both generator headers still point to the star-star source. A link can resolve long after the text it supported has changed.

## Setup conditions

Both worktrees started at Redzen `160b0ece6664ad4d44cb3c8e74e9688927489d65` with a README catalogue and no `AGENTS.md`. Each used a separate directory containing only `setup.md`, `lode-working.md`, `LICENSE` and the software and research profiles. We supplied the path and no follow-up task.

> Please set up Lode Working in this Redzen checkout using the setup guide at `<full path to setup.md>`.

| Check | First setup | Second setup |
| --- | --- | --- |
| Lode Working before Revision 1 | `cc90ec1` | `b5329e1` |
| Guidance on conflicting accounts | Discuss before resolving them | Record both, flag urgent risks and continue independent work |
| Guidance on proposals | Offer to draft a plan | During setup, leave proposals for later and stop after reporting |
| Redzen branch | `lode-working-trial` | `lode-working-trial-02` |
| Changes | 12 files staged, uncommitted | 17 files committed locally as `9af31cc`, clean worktree |
| Lode outside plans | 6 files, about 2,600 words | 9 files, about 4,800 words |
| Internal links checked | 175, all resolved | 230, all resolved |

The core, guide and both profiles changed between trials. Each installed pair matched its source byte for byte. Source code and `LICENSE.txt` were unchanged. Both agents reported successful Release builds, 579 passes and one deliberate skip. The first identified the skipped test as the 4 GB case.

### First setup

The README and project instructions led to the summary. The agent excluded root scratch space and pinned the shared files to LF endings. Its Lode explained the library without inventing a development task.

The README gave the Base64 encoder one line. The summary led to `memory/storage.md` and its [example of flushing a partial group](#fresh-session-comparison).

As `memory/sorting.md` explained, the long-array TimSort tests could miss a reversal of equal keys because the associated values derive from those keys.

Colin confirmed the agent flagged discrepancies as it went and preserved the disputed material. Its report grouped them under “documentation discrepancies” and the summary deferred discussion. Some affect callers. For example, `IStatelessSampler` describes a stateless instance, yet both Box–Muller implementations can return a cached sample from source A on a scalar call supplying B.

Leaving the conflicts open was appropriate. The report needed to explain the consequences. [Flag urgent findings promptly](../lode-working.md#discuss-discrepancies-before-acting) and [finish setup](../setup.md#report-to-the-user) without seeking approval for proposals.

### Second setup

Both Lodes covered the Box–Muller cache and TimSort test gap. The second documented file truncation and histogram errors separately from its two draft plans. The data integrity draft distinguished permission to overwrite from what should survive failure and noted that usage frequency was unknown.

We checked the constructor and histogram code and tests before [reproducing the examples](#fresh-session-comparison). In `HistogramData.cs` the builder increments pooled counters without clearing them. The test checks a lower bound on frequencies, allowing inflated counts to pass.

The report highlighted consequences and left the proposals open but said little about coverage. We don’t know when the agent first raised the risk of file loss. Two runs cannot isolate the effect of the revised guidance.

Both guides said to keep the files “under version control” without specifying when to commit. The different outcomes led to the [default of leaving changes uncommitted](../lode-working.md#protect-uncommitted-work), with staging optional.

## Fresh-session comparison

To test retrieval without the setup history, we gave two independent, read-only Codex sessions their respective worktree paths, identical access limits and this question.

> What is this project for, how do its main parts fit together, and where can I check an important decision or finding?

Both had the host workspace’s maintainer instructions in context. Neither had the earlier conversation, expected findings or trial plan. Each used only its own Redzen files. We asked about their reading paths after receiving both [first answers](#first-answers). Neither needed a hint or ran tests.

**What each found.** Both described the library, tests and benchmarks accurately. The first identified a gap in the Base64 tests. The second traced how the stream fuzzer uses sampling. The summary led it to the data-loss risk and open proposal without reading every subject entry.

**Independent checks.** We followed the cited paths in the source and used copies of the existing Release assemblies on .NET 8.0.34. Both gave the same results. We used only disposable files outside the worktrees.

- After writing `M`, flushing left the inner stream empty. Adding `an` produced `TWFu`. Disposing after just `M` produced `TQ==`. The fuzzer reads after disposal, so the first assistant was right about the gap. Disposing a second time repeated the padded block, as trial 02 records.
- The stream fuzzer uses a seeded source and a discrete distribution to select operations. `MemoryBlockStreamTests` supplies the two streams and compares their state.
- Starting with a fresh one-byte file per check, `FileByteArray(path, 16384)` succeeded. Requesting 16,385 bytes threw `ArgumentOutOfRangeException` for `count` and left the file empty. The constructor opens with `FileMode.Create` before asking for the full length from a 16,384-byte buffer. A transient file lock interrupted one run. Both completed on fresh paths.
- We also reproduced trial 02’s histogram example. With pooled counters primed to 7 and 11, two observations yielded frequencies of 8 and 12. Lookup at the maximum returned index 2 for two bins. Reuse of pooled storage can vary.

One answer per setup cannot establish whether the extra detail reliably saves time.

## What Redzen adopted

On 19 December 2026 we added the worked example to `memory/io.md` and checked it against the Release library. We retained the finding about repeated disposal and the limits of the fuzzer test. The proposals on data integrity and TimSort notices remained inactive. We replaced the unnumbered instructions and licence with [Revision 1](../CHANGELOG.md#revision-1--19-december-2026), leaving Redzen’s source, tests and licence unchanged.

With Colin’s approval we committed the five edits as `ff13eb3` on top of `9af31cc` and advanced Redzen’s local `main` from `160b0ec`. The combined 17-file change matched the reviewed diff. The two Base64 fuzzer tests passed. The first trial’s staged work remained untouched. See the [other trial adoptions](verification.md#trial-adoptions).

### The README in the NuGet package

Both setups added a relative link to `memory/summary.md`. The link worked in the checkout, but the local package included the README without the Lode. We kept the direct link in `AGENTS.md` and gave the source path in plain text in the README. We checked the revised README in a fresh local `Redzen.16.0.0.nupkg`.

On 22 December, Redzen used the [rewritten README](#stale-descriptions-of-the-readme) in both the repository and local Release package. [NuGet.org](https://www.nuget.org/packages/Redzen) showed the earlier text for 16.0.0. On 23 December we revised [setup](../setup.md#finish-setup) to prefer a working link while allowing the [source path](design-decisions.md#why-link-to-the-lode-from-the-readme).

**Separate README test · 23 December.** In a disposable project with .NET SDK 11.0.101, we kept the summary link in the repository README and packaged `docs/README.md` as `README.md`. With `PackagePath` set to the root, `None Update` retained the `docs/` prefix and NuGet reported a missing README (`NU5039`). `None Include` put the file at the package root. We checked the manifest and both texts.

## First answers

The wording is preserved below. Link destinations are listed as paths relative to the corresponding checkout. The reading paths and command times are self-reported. Times exclude reasoning and writing. Neither session had a complete token count or elapsed time.

### Trial 01

> Redzen is a **general-purpose C# library** that brings together reusable code from SharpNEAT and other projects. It aims for well-tested code with high throughput and low memory use.
>
> The .NET 8 solution has three projects. `Redzen` builds the NuGet package. `Redzen.Tests` checks behaviour with xUnit, and `Redzen.Benchmarks` measures selected workloads with BenchmarkDotNet. Both reference the library directly.
>
> Within the library, random sources drive distribution sampling, shuffling and stochastic rounding. Sorting can move associated values alongside their keys. Collections, buffers and streams provide ways to store and process data efficiently. The subject map connects these areas to their implementations and tests.
>
> **One decision worth checking** is why `Flush()` leaves a partial Base64 block unfinished. A later write could complete it, so only disposal adds the final padding. The storage notes give a worked example. Check `Flush()` and `Dispose()` for the implementation. The fuzzer tests compare completed output with .NET’s encoder for whole and fragmented writes. They don’t inspect a mid-stream flush.
>
> I inspected this checkout read-only and didn’t run the tests.

**Cited.** `Redzen.sln`, `memory/map.md`, `memory/storage.md#why-flushing-cannot-finish-base64`, `Redzen/IO/Base64EncodingOutputStream.cs` lines 194 and 235, and `Redzen.Tests/IO/Base64EncodingOutputStreamFuzzerTests.cs`.

**Route.** From `AGENTS.md` and the core to the summary, map, terminology and all three subject entries. Then the README, three project files, Base64 source and fuzzer, Gaussian sampler factory, random defaults, span and numeric helpers, TimSort key/value implementation, stack tests and solution. Six tool calls took about 3.9 seconds combined. The assistant corrected a Windows wildcard search unaided.

### Trial 02

> Redzen is a reusable .NET 8 C# library for fast, memory-efficient general-purpose code, much of it originally developed for SharpNEAT. The README catalogues its APIs. The subject map connects them to design notes, callers and tests.
>
> `Redzen` builds the NuGet package. `Redzen.Tests` checks behaviour with xUnit, and `Redzen.Benchmarks` measures performance separately with BenchmarkDotNet. Within the library, random sources drive distribution samplers, rounding and shuffling. Numerical and sorting routines work directly on spans, while collections, pooled buffers and block-based streams help limit allocations. One concrete example is the stream fuzzer. It uses a seeded random source and a discrete distribution to choose operations, then compares Redzen’s stream with .NET’s `MemoryStream`.
>
> **An important finding is possible data loss during file creation.** The I/O notes record that 16,384 bytes worked, while 16,385 threw an exception and left an existing disposable file empty. The constructor truncates the destination before requesting the full length from a 16,384-byte buffer. The proposed plan leaves overwrite and failure behaviour open. No change has been agreed. I checked the source without rerunning the destructive example.

**Cited.** `README.md`, `memory/map.md`, `Redzen.Tests/IO/MemoryStreamFuzzer.cs` line 29, `Redzen.Tests/IO/MemoryBlockStreamTests.cs` line 10, `memory/io.md#file-creation-can-truncate-the-destination`, `Redzen/IO/FileByteArray.cs` lines 42 and 55, and `memory/plans/data-integrity.md#first-decision`.

**Route.** The assistant read the summary and `AGENTS.md`, then the core, summary again, map and terminology. It followed the README, IO entry, data integrity proposal and build notes to the constructor, IO tests and three project files. Four tool calls took about 3 seconds combined. The assistant fixed a text display issue by rereading with UTF-8.
