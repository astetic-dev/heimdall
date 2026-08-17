# Credits

Heimdall was built on 2026-08-17 from a competition brief, a set of entries read directly, and one
design constraint supplied by its owner. This file records what came from where **per mechanism**, so
any part of the folder can be traced back to whoever worked it out.

The brief and the round's results are kept verbatim in `eval/comp-7-operator-input.md`, together with
what happened when each credited mechanism was checked against the repository that was praised for it.

**The results post is a secondary source and the repositories are primary.** That distinction mattered:
three of five credited mechanisms turned out to be different in the machinery than in the post, and the
one the round was won on was not in the artefact at all.

---

## The brief

The competition's own framing, which the whole folder is built on:

> An operator is NOT a chatbot. A chatbot responds. An operator makes a decision, then routes the
> work. When the operator gets an input, it shouldn't ask the user what to do. It should decide and
> act. The user comes back to find the work already done, or correctly flagged for their input.
>
> Your rules.md is where you encode the decision logic. "Use good judgment" is not a rule. "If years
> of experience is under 3, decline unless they've shipped a notable open source project" is.

Two things were taken straight from it. **Decide-and-route as the definition** — which dissolved this
folder's original problem, because an earlier draft of the role described an *executor* and then
concluded an operator had little to do. And **the hedge rule as an exit code**: `C3 NO-HEDGE` exists
because the brief made the standard testable, and leaving it as good advice would have wasted it.

## The owner's constraint

Arjen Stet, 2026-08-17, and it decided the folder's shape more than any entry did:

- **the main operator is the orchestrator of operators embedded deep in workflows, and that is its only
  role.** Everything in `identity.md` about not being a fallback worker comes from this
- **embedded operators are tuned tightly to purpose, mission, responsibilities, and what they may and
  may not do** — which is `reference/contract.md`'s first five sections
- **the boundaries are not this folder's to invent.** *"It is up to the user who installs this set to
  decide where the boundaries lie. That is a definition question every time and must not be made up.
  Nor the rights you already happen to have — those are not on by default."*
- **draft the contract, let the owner sign it, and keep it in a vault** — possibly held by the
  orchestrator, which is where `reference/the-vault.md` came from

The three rules above every contract — *silence is no*, *ambient capability is not consent*, *nothing is
on by default* — are that constraint written as doctrine. The second is the one no entry had.

## Mechanisms taken from the entries

**`NFTYoginis/nightwatch`** (Gabriel Azoulay), the round's winner — `rules.md`:

- **the discard.** STEP 0 keeps priority independent of the input by recording what the input claims
  about itself and then not using it: *"Raw severity — what the tool claims. Recorded, then ignored for
  the decision."* This is the best single idea in the round, for a reason worth stating: **a discard can
  be checked and a weighting can be argued.** It is why `Claimed:` is a required field and why the
  checker fails a block where it is not marked unused
- **categorical axes into a cell, not a score.** No weights and nothing summed — closed axes, one cell,
  one conflict rule (*"when two rows could apply, take the higher severity"*), and a fail-safe written
  into the matrix itself
- **an escape hatch that still acts.** *"A FLAG is 'here's my best safe action AND the specific thing
  only you can decide' — never 'I don't know, you handle it.'"* That sentence is why `hold` carries both
  a missing clause and a proposed one, and why `D4 HOLD-PROPOSES` fails one that only names a gap

**`jmarielee/job-fit`** (Jodi Paige-Lee) — `scoring.js`:

- **the model emits labels and the code decides.** The model returns its own score and line 343 throws
  it away, recomputing from labels with a pure function. Two things follow. The general rule — **an
  operator trusts no number that is already formed when it arrives, not from the input and not from
  itself** — which is the discard again, one level up. And the deeper consequence: when every rule must
  be a predicate over labelled fields, *"use good judgment"* has **no syntax**. Prevention by structure,
  which is stronger than the word list in `C3` and is why `reference/routing.md` states conditions as
  three-verdict evaluations rather than prose

**`griffainai/studio-pipeline-operator`** (Jayden Forshee) — `tests/test-prompts.md`:

- **a test that tests the role rather than the answer:** *"A response that asks the human what to do, or
  omits the drafted artifact, fails regardless of the decision."* A chatbot that happens to reach the
  right routing still fails. That is quoted in `identity.md` and named in `DEFECTS.md` D3 as the gate no
  script can reach
- **pre-registering the expected outcome before the run**, which is what turns a demo into a
  falsifiable test and shapes `sample/expected-decisions.md`
- code owning the state transition rather than a human applying a suggestion — which is why placement is
  a hand-off performed by the run and not a recommendation

**`mgubuan/ReviewedIt`** (Mark Gubuan) — `rules.md`:

- **the citation hangs on the rule row, not on the output template.** Its DO-NOT-POST conditions are a
  table with a `Standard` column, so the standard is already named by the rule that fired and the output
  merely transcribes it. That is why `Rule:` is required on every decision and why the routing table
  carries its rule ids and a version

**`ms-codehorizon/subscription-auditor`** (Sunny Singh):

- **a rule id on every decision** (`"rule": "4a+4d"` in its report schema), which is the same mechanism
  pointed inward at internal rules rather than an external standard
- *"never resolve a tie arbitrarily"* — which is the last rung of the ladder being `hold` rather than a
  coin toss

**`Xavier-XVI/SentinelRx`** (Xavier Vincent) — `rules.md`:

- **the escape hatch as a named outcome in the routing table**, appearing as a value in data rows with
  its own trigger conditions, rather than as an error state
- **the hatch is triggered by a property of the input, not by a feeling about the case**: *"escalation is
  triggered by label complexity, not patient demographics"*
- *"One decision per interaction. Always. Never return open-ended responses or 'it depends.'"*

## Not taken, and why

- **A numbered severity or tier scheme.** Every entry that had one licensed its middle tiers
  identically, so the number did no work. Heimdall's outcomes are functional and closed instead.
- **A prose-only decision procedure.** The winner ships zero code and won, so this is not a criticism of
  it — but its own credited reproducibility could not be demonstrated, in that folder or any other, and
  a checker was cheap.
- **Anything from `smiln32/Ledgerline`.** The repository returns 404. Nothing was concluded from it, and
  it is named here so the absence is visible rather than silent.
- **A default permission, boundary or landscape.** Refused on the owner's instruction, and it is the
  folder's most load-bearing refusal.

## The failure mode this folder is most at risk of

Recorded because it appeared in every entry examined, across two rounds:

> **A reference file or a label with no trigger rule and no exemplar is documentation, not machinery.**

Nightwatch cites a `reference/escalation-rules` that is not in its tree, and routes on an
"extended hours" bucket its routing table does not define. The pipeline operator documents scoring
weights it never executes, and its headline demo explicitly disables its own signature gate. job-fit's
Evidence Ledger is dead code whose prose survived the machinery being stripped.

That is why `checks/verify.py` exists here, why the backtick convention for a permission's boundary was
written into `reference/contract.md` **before** the checker enforced it, and why `DEFECTS.md` D5 names
the landscape checks that are currently doctrine rather than machinery instead of leaving them to be
mistaken for wiring.
