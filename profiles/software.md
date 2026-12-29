# Software projects

“What would break if we changed this?” A useful Lode explains who relies on the behaviour, why it matters and how to check it. This focus on behaviour, contracts and design decisions comes from FJ Zeit’s [Lode Coding](https://fjzeit.github.io/lode).

Use this profile during [setup](../setup.md#what-to-customise) to agree local rules with the user. The profile stays in the Lode Working repository.

## What to record and check

**In `AGENTS.md`**, say when to run each check and where to find the commands. Specify which records the agent may update and under what conditions.

**In the Lode**, start with behaviour a user or another component relies on. Trace it from the caller through the code and tests. Link to the evidence and add what maintainers would otherwise have to rediscover.

- Which callers depend on an edge case the tests miss?
- What do components expect from each other? If one uses pounds and the other pence, which one handles the conversion?
- Why did the team rule out a simpler design?

When a decision spans components, explain it where maintainers look for design guidance. If the team’s design notes already cover it, link to them.

> **Example — What can a caller read after a flush?** Write one byte to our Base64 encoder and flush. The output stays empty. A later write can still complete the three-byte group. Disposing of the encoder finishes a partial group. Our test reads only after disposal.

If the team agrees to preserve this behaviour, it could add a rule to `AGENTS.md`.

> When changing the encoder, run both checks. Start each with a fresh encoder.
>
> - Write `M` and flush. Expect no output. Dispose of the encoder and expect `TQ==`.
> - Write `M`, flush, then write `an`. Expect `TWFu` before disposal.

## Making a change

Check the summary and any plan for the agreed scope and expected behaviour. Read the relevant code, its callers and the tests. Look for gaps. For example, do the tests cover data written by earlier versions?

When sources disagree, record what the code does, what the tests check and what callers were promised. Explain the consequences. [Pause dependent work](../lode-working.md#discuss-discrepancies-before-acting) unless the user has decided or explicitly delegated the choice.

Follow local build instructions and run the checks. Before moving on, [update the affected entries](../lode-working.md#revise-entries-as-you-learn). Explain how the software works now and why. Say what you verified and what remains uncertain.

When responsibility moves between components, check that the map and topic entries still lead to the right code. A link to the old file may still work.

## Maintaining an energy billing service

A resident asks their housing cooperative for a copy of a £25 energy bill. The service recalculates the charge at the new tariff, so the reprint shows £30.

**When may the agent update the billing guide?** See the local rule in `AGENTS.md`.

```markdown
# Energy billing service

At the start of each session, read and follow [Lode Working](lode-working.md).
Then read the [project summary](memory/summary.md).
Local rules in this file take precedence.

Keep the billing rules map and unit definitions current.
When changing a billing rule or fixing how the service applies it,
run the billing tests listed in `CONTRIBUTING.md`.
Once they pass, update `docs/billing-rules.md` with the reason for
the rule and the name of the test that covers it.
```

**How can we reproduce the fault?** `memory/summary.md` links to the failing test and the agreed work.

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

**What can we implement now?** `memory/plans/invoice-reprints.md` separates the authorised fix from the open question about older invoices.

```markdown
# Invoice reprints

The regression test reproduces the [reprint fault](../summary.md#map).
Implementation has not started.

The team authorised us to save the rate on each new invoice line,
use it when reprinting those invoices and rerun the test.

Check the stored rate directly, then check that the reprint shows
the original rate and charge. A correct charge alone would not prove
that we saved the rate.

Older invoices record the charge but omit the rate.
Do archived copies show both?
Ask the team before implementing any fallback.
```

**Why save the rate and check it separately?** Once the billing tests pass, the agent checks how `reprint` gets the rate and adds this explanation to `docs/billing-rules.md`.

> Residents need to see which rate we used to calculate their bill. We can’t always recover it from the charge. If we issue a bill for 0 kWh, both 25 and 30 p/kWh give £0. In `billing.py`, `issue_invoice` saves the rate on each new line and `reprint` reads it.
>
> Check stored values separately when the output could be correct without them. Dividing £25 by 100 kWh would give 25 p/kWh even if we never saved the rate. That’s why `test_reprint_after_rate_change` checks both the stored rate and what the resident sees. The test alone can’t prove that `reprint` used the stored rate.

**What changes in the summary?** Update the map to say the test now confirms that the line stores 25 p/kWh and the reprint shows that rate and £25.

When [closing the plan](../lode-working.md#close-plans), replace its link with a link to the billing guide. Explain in the summary why the resident’s request is still open.

> The resident’s £25 bill predates the fix. The service stored the charge but no rate. Do archived copies show both? Any fallback still needs the team’s approval.

**Can we now send the resident a corrected copy?** In a later session, the agent draws on the updated summary.

> We don’t know yet. The test issues a new invoice. The resident’s bill predates the fix. We need to check whether archived copies show the original rate and charge. The team hasn’t approved a fallback.
