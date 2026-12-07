# Software projects

Use this profile when the deliverable is software that someone will maintain. At the start of a change, identify the behaviour the user needs, the part of the system that owns it, and how to tell whether it works.

Keep source and tests in the layout used by the project's language or framework. Start with the current objective in `memory/summary.md`. When a design choice affects several parts of the code, give its rationale a stable home, such as `memory/decisions.md` or the project's existing architecture records.

- Read the relevant implementation, tests, and local build instructions. Keep useful verification commands in the project's existing developer guide or `AGENTS.md`.
- Capture knowledge a maintainer could miss by reading the code alone. Examples include why an interface accepts a particular unit, which caller relies on an edge case, and why a simpler-looking design was rejected.
- After changing behaviour, run the relevant check and update any memory that describes the old behaviour. Point to the owning code and test by name or relative path. If the check cannot run, record what remains unverified.
- If a memory entry disagrees with the implementation, use the code and tests to establish what happens today. Check the intended behaviour with the user or the agreed requirement before treating either the implementation or the note as mistaken.

For example, an offer sheet supplies rates in pence while a bill displays pounds. Once implemented and verified, a brief note might say “The public input is pence per kWh so the operator can enter rates directly from the offer. For 100 kWh at 25 p/kWh the energy charge is £25. The unit-conversion test covers this boundary.” Until the test passes, keep that example in the plan as an acceptance criterion.

The emphasis on present behaviour, contracts, and engineering rationale comes from fjzeit’s Lode Coding method. [Lode Coding](https://fjzeit.github.io/lode)
