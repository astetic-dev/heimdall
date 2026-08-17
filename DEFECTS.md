# Defects

What is wrong with this folder, kept in the folder. An entry stays open until evidence closes it, not
an opinion. Written 2026-08-17, at the first build.

---

## D1 — nothing has ever been routed for real

**Open. The largest gap.**

Every gate is proved mechanically and none is proved in use. The selftest shows that a contract with a
hedge in it fails and a decision with no rule id fails. Nothing yet shows that a real landscape,
declared by somebody who was not here, produces routings that person agrees with.

The whole of the judgement is unevidenced: whether the five outcomes are the right five, whether the
tie-break ladder resolves the ties that actually occur, whether `hold` fires often enough to be useful
and rarely enough to be trusted.

Closes when a real landscape has been declared and a week of items has gone through it, with the
disagreements written down.

## D2 — the proof the winner of that round was praised for is the proof this folder lacks

**Open, and it is the specific shape D1 should take.**

The operator round was won on a **cold run**: three inputs the folder had never seen, decided by a fresh
model, matching the owner's own calls. Reading those repositories showed no such receipt existed in any
of them — but the standard is still the right one, and this folder does not meet it either.

What that receipt has to be here: a landscape declared by somebody else, ten items they wrote, their own
routings recorded **before** the run, and the run's routings beside them. Agreement rate, and every
disagreement kept. Anything less is a demonstration.

## D3 — one gate is not in the script, and it is the one that defines the role

**Open, and probably permanent.**

The test that separates an operator from a chatbot is stated in `identity.md`:

> A reply that asks you what to do, or that leaves the item where it was, fails — whatever it concluded.

`checks/verify.py` can see a malformed decision block. It cannot see a reply that hedged in prose while
producing a tidy block, and it cannot see an item that was decided but never moved. Both are the
signature failure of this role and both need a reader.

Mitigation, not a fix: the `PLACED OR HELD` gate states it, and `Placed:` is required for `route`. A run
that writes a destination it did not write to satisfies the checker and fails the role.

## D4 — the vault's signature is a record of intent, not a proof

**Open, accepted, and stated in `reference/the-vault.md`.**

A signature is a typed name and a date in a markdown file. Anyone who can write the file can write the
signature, so it proves nothing cryptographically. What it does give: an authority that is dated,
attributed, diffable, and versioned so a ledger entry can point at it.

Cryptographic signing is the owner's to add and is deliberately not specified here — a scheme invented
by this folder would be a default, and defaults are what this folder refuses.

## D5 — `checks/verify.py` cannot see the landscape

**Open.**

Contracts and decisions are checked one file at a time. Nothing checks the landscape as a whole, and
that is where a class of real defects lives:

- two contracts whose scopes overlap without nesting, which the ladder will tie on forever
- a register pointing at a version the vault does not hold
- an inbox two contracts both claim
- a contract whose declared inbox nothing ever places into

Each is checkable and none is checked. `reference/the-vault.md` describes the register check as a
procedure a run performs, so it is currently doctrine rather than machinery — the exact failure mode
`CREDITS.md` records from the round.

## D6 — the hedge list is a word list

**Open, accepted.**

`C3 NO-HEDGE` matches twenty-one phrases. It therefore misses every hedge phrased differently — *"handle
these carefully"*, *"the operator will know"*, a condition with no threshold at all — and can fire on a
sentence where one of its words is innocent.

It is a failure and not a warning anyway, because the cost is asymmetric: a false fire costs one
rewording, and a missed hedge is a decision nobody made that everybody assumes was made.

## D7 — `split` is the outcome most likely to be wrong

**Open.**

Three conditions gate it, and the third — each part must be a contiguous quotable span — is doing most
of the work. An item with two requests woven through one paragraph is a genuine split that this rule
refuses, and it lands in `hold`. That is the safe direction, and it is still a wrong answer.

No fixture proves the boundary is in the right place, because no real inbox has been run.

## D8 — no cold reader

**Open.**

Everything here was written in one session by the author of the four sibling roles. Nobody who did not
build it has opened `README.md`, declared a landscape and tried to route anything. Across this family
that is the defect that keeps finding real problems when it is finally paid.

---

## Not a defect, on purpose

**This folder is not portable, and the other four are.** Mimir, Cassini, Forseti and Kvasir are dropped
beside any work and used immediately. Heimdall needs a register and a vault first.

That is a consequence of the role, not a shortcoming of the build. An orchestrator that shipped with a
guessed landscape, or with permissions switched on by default, would be inventing authority — and
inventing authority is the one thing this folder exists to make impossible. The empty vault is the
feature.
