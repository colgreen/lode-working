# Choosing a tray for a shelf

This fictional project uses the tray comparison from the [setup guide](../setup.md). Its `AGENTS.md` tells the assistant to distinguish shelf measurements from supplier dimensions and to keep decisions in `memory/summary.md`. The summary changes as the comparison progresses.

## Session one

The user measures the clear width between the shelf uprights twice. Both readings are 295 mm. The first candidate, Tray A, is 302 mm wide according to its dimension drawing. The user rules it out and wants to consider another tray later.

The assistant saves the following in `memory/summary.md`.

```markdown
# Document tray

Choose a tray for the study shelf. The user measured 295 mm clear width
between the uprights twice. Use the tray's external width including any rim.
Tray A is ruled out. Its drawing gives an external width of 302 mm.

Next, check the external width of the next candidate. Shelf depth is still unknown.
```

## Session two

In a fresh session the user says, “I found Tray B. Its drawing says 288 mm wide including the rim. Will it fit?”

The assistant follows `AGENTS.md` to the summary and replies, “It fits across the shelf with 7 mm to spare. Tray A was 7 mm too wide for the same opening. To check the full fit, we still need the usable shelf depth and Tray B’s external depth.”

The assistant keeps the original measurement and replaces the final line of the summary with the new state.

```markdown
Tray B passes the width check. Its drawing gives 288 mm including the rim,
leaving 7 mm across the opening. Next, compare shelf depth with tray depth.
```
