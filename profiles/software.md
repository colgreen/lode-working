# Software projects

Use this profile to adapt the [project instructions](../setup.md#what-to-customise) for maintainers. The focus on behaviour, contracts and design decisions comes from FJ Zeit’s [Lode Coding](https://fjzeit.github.io/lode).

## What to record and check

- **Before a change**, check the summary and any plan for the agreed scope. Identify the behaviour the user needs, which component owns it and how to verify it. Read the implementation, tests and local build instructions.
- **Explain what code alone can’t tell you.** Why does an interface use these units? Which caller relies on an edge case? Why did the team reject a simpler design? Keep decisions spanning components where maintainers look for architectural guidance.
- **When code, tests or requirements disagree**, record observed behaviour, test coverage and what callers were promised. Explain the consequences. [Pause dependent changes](../lode-working.md#discuss-discrepancies-before-acting) until the user decides or explicitly delegates the choice.
- **After a change**, run the relevant checks. Record results and gaps in the Lode. Point to the code and tests by name or path. Keep useful commands in the developer guide or `AGENTS.md`.

Follow the project’s language or framework conventions for source and test locations.

## Maintaining an energy billing service

A housing cooperative bills residents for energy. Its `AGENTS.md` gives the agent permission to update the billing guide once the tests pass.

```markdown
# Energy billing service

At the start of each session, read and follow [Lode Working](lode-working.md).
Then read the [project summary](memory/summary.md).
Local rules in this file take precedence.

Keep the billing rules map and unit definitions current.
When changing a billing rule, run the billing tests in `CONTRIBUTING.md`.
Once they pass, update `docs/billing-rules.md` with the reason for
the rule and the name of the test that covers it.
```

The summary in `memory/summary.md` explains the fault and links to the agreed work.

```markdown
The service bills residents for energy. To show how we calculated
the original charge on [reprints](plans/invoice-reprints.md), we
agreed to save the tariff rate on each new invoice line. Reprints of
older invoices are still under discussion.

## Map

- The [billing guide](../docs/billing-rules.md) explains how we issue
  and reprint invoices.
- [Calculation tests](../tests/test_billing.py) check charges, including
  £25 for 100 kWh at 25 p/kWh.
- The [reprint test](../tests/test_invoices.py) issues that invoice,
  raises the tariff to 30 p/kWh and reprints it. The reprint shows £30.
  We expect the original 25 p/kWh and £25.

## Terminology

Rates use pence per kilowatt-hour (p/kWh) to match the supplier’s offer sheet.
```

The plan in `memory/plans/invoice-reprints.md` separates the next action from an open proposal.

```markdown
# Invoice reprints

The regression test reproduces the [reprint fault](../summary.md#map).
Implementation has not started.

The team authorised saving the rate on each new invoice line and
rerunning the test. Check the stored rate directly, then check that
the reprint shows the original rate and charge. A correct charge
alone would not prove that we saved the rate.

For older invoices, we could recover charges from archived copies.
Ask the team before implementing any fallback.
```
