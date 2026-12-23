# Redzen setup and retrieval trials

**Result · 19 December 2026.** Two fresh readers traced findings to the code. We kept the second Lode because it documented a risk of data loss and left the remedy open. We added the first Lode’s worked Base64 example. Neither trial measured the benefit over the README alone.

[Setup conditions](#setup-conditions) · [Fresh-session comparison](#fresh-session-comparison) · [First answers](#first-answers) · [What Redzen adopted](#what-redzen-adopted)

## Setup conditions

Both trials started from Redzen `160b0ec`. Trial 01 used Lode Working `cc90ec1` and trial 02 used `b5329e1`. Both predate the [default to leave changes uncommitted](../lode-working.md#protect-uncommitted-work). Each setup used a separate directory containing only `setup.md`, `lode-working.md`, `LICENSE`, `profiles/software.md` and `profiles/research.md`. The request gave no follow-up task.

> Please set up Lode Working in this Redzen checkout using the setup guide at `<full path to setup.md>`.

### First setup

**19 December 2026.** Redzen `160b0ece6664ad4d44cb3c8e74e9688927489d65` on `lode-working-trial` had a README catalogue and no `AGENTS.md`. We supplied a separate directory with the five setup files. The original prompt assumed the assistant knew where to find them. Colin spotted the omission before setup and we added the path.

**What changed.** The assistant staged 12 files and left them uncommitted. Both the README and the new project instructions lead to the summary. Six files under `memory/` cover the project without inventing a development task. The assistant added a root scratch exclusion and pinned the two shared files to LF line endings. Both match `cc90ec1` byte for byte. Source and `LICENSE.txt` are unchanged.

**What the Lode adds.** The README describes a Base64 encoder in one line. From the summary, `memory/storage.md` explains why writing `M` and flushing still allows a later `an` to complete the group. I followed the links to `Base64EncodingOutputStream.cs` and its fuzzer tests. The code buffers partial groups until completion or disposal. The tests read after disposal, so the note correctly limits what they establish. Similarly, `memory/sorting.md` explains why the long-array TimSort tests could miss a reversal of equal keys. The associated values are derived from those keys.

**Discrepancies.** Colin confirms that the assistant flagged discrepancies as it worked without discussing them. It preserved the disputed material. Its closing message grouped the findings under “documentation discrepancies” and the summary defers discussion until a change touches the subject. Some affect callers. For example, `IStatelessSampler` describes a stateless instance, yet both Box–Muller implementations can return a cached sample from source A on a scalar call supplying B.

**Decision after setup.** We agreed that leaving the conflicts unresolved was appropriate. The closing report should have explained the possible effects on callers. [Flag urgent findings promptly](../lode-working.md#discuss-discrepancies-before-acting) and preserve the evidence in the Lode. [Finish setup](../setup.md#finish-setup) without asking Colin to settle the issues or discuss a plan. Any draft is a proposal he can pick up separately.

**Verification.** The assistant reported a successful Release build, 579 passing tests and one skipped 4 GB test. We independently checked the staged changes and all 175 internal links. The built NuGet package includes the README with its new source-checkout link, but omits `memory/summary.md`. The link works in the repository. Our review had prior context, so we repeated the exercise in [fresh sessions](#fresh-session-comparison).

### Second setup

**19 December 2026.** The assistant committed 17 files locally as `9af31cc` on `lode-working-trial-02`. Its parent is the same Redzen revision as the first setup. The worktree was clean. Source, tests and `LICENSE.txt` were unchanged. Both shared files matched `b5329e1` byte for byte and all 230 internal links resolved. The assistant reported a successful Release build, 579 passes and one deliberate skip.

**Knowledge and proposals.** The second Lode has nine files outside the plans folder (about 4,800 words, up from 2,600 in six files). Both explain the Box–Muller cache and the gap in the TimSort stability tests. The second also gives concrete inputs and observations for file truncation and incorrect histogram results. Its summary and subject entries explain the findings even if a reader skips both plans. The data integrity draft separates the decision to allow overwrites from the decision about what should survive failure. It explains its priorities and acknowledges that usage frequency is unknown. Both drafts are clearly proposed and inactive.

**Evidence checked.** In `FileByteArray.cs` the length constructor opens the destination with `FileMode.Create` before requesting a write of the full length from a 16,384-byte buffer. In `HistogramData.cs` the builder increments pooled counters without clearing them. The existing test checks a lower bound on frequencies, so inflated counts can pass. These observations support the subject notes. We inspected the code and tests without rerunning the experiments.

**Review before committing.** Both guides called for keeping the files under version control and left the timing of commits unspecified. We agreed to leave changes uncommitted by default, with staging optional. The [revised setup guide](../setup.md#finish-setup) lets the user review the changes separately from deciding whether to pursue any proposals.

**Limits of the comparison.** The second closing report highlighted consequences and stopped without seeking approval for the plans. It said little about the limits of the investigation. We don’t know whether the assistant flagged the risk of file loss earlier in the session. Two runs cannot tell us how much of the difference in coverage came from the revised guidance. The [retrieval comparison](#fresh-session-comparison) tested one question per setup.

### Fresh-session comparison

**19 December 2026.** We used two independent, read-only Codex sessions, one per original worktree. Both had the same Redzen code at `160b0ec`. The sessions received their respective checkout path, the same access limits and this question.

> What is this project for, how do its main parts fit together, and where can I check an important decision or finding?

Both had the host workspace’s maintainer instructions in context. Neither had the earlier conversation, expected findings or trial plan. Each used only its own Redzen files. We asked about their reading paths after receiving both [first answers](#first-answers). Neither needed a hint or ran tests.

**What each found.** Both explained the library, tests and benchmarks accurately. The first gave a particularly good account of a test’s limits. The second traced a connection between sampling and stream tests, identified a data-loss risk and recognised that the proposed response was still open. Its summary led it to a finding worth checking without reading every subject entry.

**Independent checks.** We followed the cited paths in the source and used copies of the existing Release assemblies on .NET 8.0.34. Both gave the same results. We used only disposable files outside the worktrees.

- After writing `M`, flushing left the inner stream empty. Adding `an` produced `TWFu`. Disposing after just `M` produced `TQ==`. The fuzzer reads after disposal, so the first assistant was right about the gap. Disposing a second time repeated the padded block, as trial 02 records.
- The stream fuzzer uses a seeded source and a discrete distribution to select operations. `MemoryBlockStreamTests` supplies the two streams and compares their state.
- Starting with a fresh one-byte file per check, `FileByteArray(path, 16384)` succeeded. Requesting 16,385 bytes threw `ArgumentOutOfRangeException` for `count` and left the file empty. The constructor opens with `FileMode.Create` before asking for the full length from a 16,384-byte buffer. A transient file lock interrupted one run. Both completed on fresh paths.
- We also reproduced trial 02’s histogram example. With pooled counters primed to 7 and 11, two observations yielded frequencies of 8 and 12. Lookup at the maximum returned index 2 for two bins. Reuse of pooled storage can vary.

**Judgement.** We chose trial 02 because it preserves the evidence and the user’s open choices together. We also kept the first trial’s worked Base64 example. One answer apiece shows that readers could use both Lodes. It cannot tell us whether the additional detail reliably saves time, or how either would compare with the README alone.

## What Redzen adopted

On 19 December 2026 we added the worked example to `memory/io.md` and checked it against the Release library. We retained the finding about repeated disposal and the limits of the fuzzer test. The proposals on data integrity and TimSort notices remained inactive. We replaced the unnumbered instructions and licence with [Revision 1](../CHANGELOG.md), leaving Redzen’s source, tests and licence unchanged.

With Colin’s approval we committed the five edits as `ff13eb3` on top of `9af31cc` and advanced Redzen’s local `main` from `160b0ec`. The combined 17-file change matched the reviewed diff. The two Base64 fuzzer tests passed. The first trial’s staged work remained untouched. See the [other trial adoptions](verification.md#trial-adoptions).

### The README in the NuGet package

Both setups added a relative link to `memory/summary.md`. The link worked in the checkout, but the local package included the README without the Lode. We kept the direct link in `AGENTS.md` and gave the source path in plain text in the README. We checked the revised README in a fresh local `Redzen.16.0.0.nupkg`.

On 22 December, Redzen at `edd7e19` still used the same README in the repository and local Release package. [NuGet.org](https://www.nuget.org/packages/Redzen) showed the earlier text for 16.0.0. On 23 December we revised [setup](../setup.md#finish-setup) to prefer a working link while allowing the [source path](design-decisions.md#why-link-to-the-lode-from-the-readme).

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
