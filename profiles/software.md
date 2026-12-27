# Software projects

Use this profile when the deliverable is software that someone will maintain. At the start of a change, identify the behaviour the user needs, the part of the system that owns it, and how to tell whether it works.

Keep source and tests in the layout used by the project's language or framework. Check the project summary and any relevant plan for the scope of the agreed change. Record the rationale for design choices affecting several components where maintainers already look for architectural decisions.

- Read the relevant implementation, tests, and local build instructions. Keep useful verification commands in the project's existing developer guide or `AGENTS.md`.
- Capture knowledge a maintainer could miss by reading the code alone. Examples include why an interface accepts a particular unit, which caller relies on an edge case, and why a simpler-looking design was rejected.
- If the code, tests, requirements or Lode entries disagree, record what the software does, what the tests cover and what the records say callers can expect. Explain the consequences to the user. Continue documenting the project. [Pause and discuss the discrepancy](../lode-working.md#discuss-discrepancies-before-acting) before making a change that depends on the intended behaviour.
- After an agreed change, run the relevant check and update the affected entries. Point to the owning code and test by name or relative path. Explain what changed and what remains unverified.

The emphasis on present behaviour, contracts, and engineering rationale comes from fjzeit’s Lode Coding method. [Lode Coding](https://fjzeit.github.io/lode)

## Maintaining an energy billing service

A housing cooperative maintains a service that issues energy bills to residents. Its maintainers might put these standing instructions in `AGENTS.md`.

```markdown
# Energy billing service

At the start of each session, read and follow [Lode Working](lode-working.md).
Then read the [project summary](memory/summary.md) for context and any work in progress.
Project-specific rules in this file take precedence.

Keep the map of billing rules and the definitions of units up to date.
When changing a billing rule, run the billing tests listed in `CONTRIBUTING.md`.
Once the tests pass, update `docs/billing-rules.md` with the reason for
the rule and the name of the test that covers it.
```

The summary in `memory/summary.md` points to the work in progress.

```markdown
The service bills residents for their energy use. Our current focus is
[invoice reprints](plans/invoice-reprints.md). The agreed fix covers
new invoices only. Reprints of older invoices are still under discussion.

## Map

- The [billing guide](../docs/billing-rules.md) explains the rules for
  issuing and reprinting invoices. Residents need to see how we calculated
  their original bill. We agreed to save the tariff rate on each new
  invoice line so reprints show the original rate and charge.
- [Calculation tests](../tests/test_billing.py) check charges, including
  the £25 charge for 100 kWh at 25 p/kWh.
- The [reprint test](../tests/test_invoices.py) issues an invoice for
  100 kWh at 25 p/kWh, raises the tariff to 30 p/kWh and reprints the
  invoice. It expects 25 p/kWh and £25. The reprint currently shows £30.

## Terminology

Rate (p/kWh) means pence per kilowatt-hour. Operators enter rates in
these units to match the supplier's offer sheet.
```

The plan in `memory/plans/invoice-reprints.md` gives the next session enough context to continue.

```markdown
# Invoice reprints

The regression test reproduces the [reprint fault](../summary.md#map).
Implementation has not started.

The team authorised saving the tariff rate on each new invoice line
and rerunning the test. Check that the issued invoice line stores the
original rate and that the reprint shows both the rate and the charge.

For older invoices, one proposal is to recover the original charge
from archived copies. Check with the team before implementing a fallback.
```
