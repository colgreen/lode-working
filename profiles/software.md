# Software projects

Use this profile when the deliverable is software that someone will maintain. At the start of a change, identify the behaviour the user needs, the part of the system that owns it, and how to tell whether it works.

Keep source and tests in the layout used by the project's language or framework. Use the handover named in the project's `AGENTS.md` to find the current objective. Record the rationale for design choices affecting several components where maintainers already look for architectural decisions.

- Read the relevant implementation, tests, and local build instructions. Keep useful verification commands in the project's existing developer guide or `AGENTS.md`.
- Capture knowledge a maintainer could miss by reading the code alone. Examples include why an interface accepts a particular unit, which caller relies on an edge case, and why a simpler-looking design was rejected.
- After changing behaviour, run the relevant check and update any memory that describes the old behaviour. Point to the owning code and test by name or relative path. If the check cannot run, record what remains unverified.
- If a memory entry disagrees with the implementation, use the code and tests to establish what happens today. Check the intended behaviour with the user or the agreed requirement before treating either the implementation or the note as mistaken.

The emphasis on present behaviour, contracts, and engineering rationale comes from fjzeit’s Lode Coding method. [Lode Coding](https://fjzeit.github.io/lode)

## Maintaining an energy billing service

A housing cooperative maintains a service that issues energy bills to residents. Its maintainers might put these standing instructions in `AGENTS.md`.

```markdown
# Energy billing service

Start with the [project summary](memory/summary.md).
When changing a billing rule, run the billing tests listed in `CONTRIBUTING.md`.
Once the tests pass, update `docs/billing-rules.md` with the reason for
the rule and the name of the test that covers it.
```

While the team is working on invoice reprints, `memory/summary.md` might read as follows.

```markdown
Staff need to reprint an issued invoice after a tariff change. The reprint
currently looks up the latest rate, so it can show a different energy charge.

Operators enter rates in pence per kWh to match the supplier's offer sheet.
The calculation test in `tests/test_billing.py` confirms that 100 kWh
at 25 p/kWh gives an energy charge of £25.

We agreed to save the rate on each new invoice line when the invoice is
issued. Next, add a regression test in `tests/test_invoices.py` that bills
100 kWh at 25 p/kWh, changes the tariff to 30 p/kWh after issue, and
checks that the reprinted invoice still shows a £25 energy charge.
```
