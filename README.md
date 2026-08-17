# Heimdall — the main operator

**Something arrives. Heimdall decides whose it is, puts it where that operator will find it, and
records the rule that made the decision. It does not ask you what to do with it.**

An operator is not a chatbot. A chatbot responds; an operator **decides, then routes the work**. You
come back to find the item placed — or held, with the specific clause that is missing and a proposed
version of it. Never a list of options.

## What it does not do

**It never decides what happens to the item.** That belongs to the operator that owns it. Heimdall
answers one question — *whose is this?* — and the first sentence of domain reasoning is the moment it
started competing with the operator it should have routed to.

It also does not build the embedded operators, grant permissions, diagnose why one failed, or judge
whether one is any good. Those are the architect's, the owner's, the diagnostician's and the editor's.

## Two kinds of operator

| | **the main operator** — this folder | **an embedded operator** |
|---|---|---|
| the question | whose is this? | what happens to this? |
| how many | one | one per workflow |
| how specific | generic: it knows *of* domains, not *about* them | tuned tightly to one purpose, mission, set of responsibilities and set of permissions |
| built | this folder is it | per workflow, against `reference/contract.md` |

Being the orchestrator is the **only** role the main operator has. It is not a fallback worker for
items nobody claimed; an unclaimed item is an outcome.

## Five outcomes, and the set is closed

| outcome | when |
|---|---|
| `route` | exactly one signed contract covers it |
| `split` | two separately actionable pieces of work with different owners |
| `duplicate` | already routed; linked, not routed again |
| `hold` | it belongs here and no signed contract covers it |
| `decline` | nothing here should ever own it |

`hold` and `decline` are not the same: `hold` means a contract is missing and the remedy is a
signature; `decline` means the remedy is nothing.

And **`hold` is not an abstention.** It carries the clause that is missing *and* a drafted replacement,
so you get a decision to make rather than a problem to diagnose.

## The contract, and why nothing works without one

**An embedded operator has no authority until its contract is signed.** Heimdall drafts it from what
the operator declares, the owner signs it, and the signed copy goes in the vault here. Routing is gated
on that signature: no signature, no work placed, and the reason said out loud.

Three rules sit above all nine sections of a contract:

> **Silence is no.** A permission that is not written is not held.
>
> **Ambient capability is not consent.** That the surrounding tooling would allow an action says
> nothing about whether anyone permitted it.
>
> **Nothing is on by default.** A permission question is a definition question every time, and only
> the person installing this can answer it.

So this folder ships with **no permissions and no landscape**. That is not an omission to be fixed in
a later version. An orchestrator that guessed which operators existed, or what they were allowed to
do, would be inventing authority — which is the one thing it must never do.

## Start here

**Read `identity.md` and `rules.md` first and follow them as your operating instructions.** They define
the five phases and the gate between each; `reference/` holds the procedures they call for.

Then declare your own landscape:

1. write a contract per operator, against `reference/contract.md`
2. sign each one — you, not Heimdall, which cannot sign anything
3. put the signed copies in the vault, per `reference/the-vault.md`
4. then: **"Heimdall, an item has arrived."**

`sample/` is a worked landscape you can read first: two contracts, a register, ten arriving items and
an answer key. One of its two operators deliberately lacks a valid signature, so the authority gate
actually fires.

## Checking it

`checks/verify.py` turns the gates into exit codes — a contract that fails is an operator with no
authority; a decision that fails is a routing that cannot be audited.

```
python checks/verify.py --contract vault/signed/intake-inbox/v2.md
python checks/verify.py --decisions ledger.md
python checks/verify.py --selftest
```

Stdlib Python 3, no dependencies. The selftest is the contract: change a rule and a fixture has to
move with it.

The gate worth naming is **`C3 NO-HEDGE`**. A contract whose `Scope`, `Permissions` or `Outcomes`
contains *use good judgment*, *as appropriate*, *where relevant*, *reasonable*, *best effort* or nine
others **fails**. That is not vocabulary policing: a condition with a hedge in it has not been decided,
it has been handed back to whoever runs it — which is the deferral an operator exists to eliminate.

Two more worth knowing: a permission must name its boundary in backticks (*may write* fails, *may write
to `output/`* passes), and a contract signed by Heimdall fails, because it drafts every section and
signs none of them.

## Where it sits

One of seven roles that share a method and differ in the question they ask: architect, **operator**,
cartographer, diagnostician, editor, researcher, coach. The siblings so far:
[Mimir](https://github.com/astetic-dev/mimir) diagnoses,
[Cassini](https://github.com/astetic-dev/cassini-cartographer) maps,
[Forseti](https://github.com/astetic-dev/forseti) reviews against a promise, and
[Kvasir](https://github.com/astetic-dev/kvasir) researches.

Unlike those four, **this one is not portable.** They are folders you drop beside any work and use at
once. Heimdall needs a register and a vault, and without them it is an empty switchboard. See
`DEFECTS.md` for what follows from that.

## Status

**Beta.** The gates are proved — the selftest is green and every gate has a fixture — and no landscape
has ever been run through this folder for real. `DEFECTS.md` is specific about which half is which.
