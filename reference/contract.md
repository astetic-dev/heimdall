# The contract

What an embedded operator must declare before it has any authority at all. Heimdall **drafts** it from
what the operator says about itself, the owner **signs** it, and the signed copy lives in the vault.

Three rules govern everything below, and they are the reason this file is longer than a template needs
to be.

> **Silence is no.** A permission that is not written is not held.
>
> **Ambient capability is not consent.** That the surrounding tooling would allow an action says
> nothing about whether anyone permitted it.
>
> **Nothing is on by default.** Not the boundaries of the environment, not the right to write, not
> whatever the last operator was allowed. A permission question is a definition question every time,
> and only the owner can answer it.

---

## The nine sections

Every one is required. `N/A` is a legal value; blank is not, because blank cannot be told apart from
forgotten.

### 1 Purpose — one task, one sentence

What this operator is for. If the sentence needs an *and*, this is two operators and the contract is
refused. The commonest failure in a landscape is an operator that grew a second job while its purpose
still described the first.

### 2 Mission — what good looks like when it has finished

Not a restatement of the purpose. The purpose says what it does; the mission says how you would know
it did it well. *"Every message leaves the inbox the same day"* is a mission. *"Handle messages
properly"* is a hedge with ambition.

### 3 Responsibilities — and the ones it does not have

Two lists, both required, and the second is the load-bearing one. What it is accountable for, and what
a reader would reasonably assume it handles and it does not. A responsibility nobody disclaimed is a
responsibility somebody will assume.

### 4 Scope — the conditions Heimdall matches against

This is the section routing runs on, so it is the one that must survive a stranger. State it as
conditions that can be **evaluated**, not as a description:

| not a scope | a scope |
|---|---|
| *messages about projects* | *an inbound email whose thread has a project code in the subject or body* |
| *urgent infrastructure work* | *a monitoring signal from the platform channel, any severity* |
| *anything customer-facing* | *an item whose declared origin is the public contact form* |

The test: **could two people, reading only this, disagree about whether a given item is in scope?**
If yes, the scope is prose and routing will guess.

Narrower is better. Where two contracts both cover an item the narrower one wins, so a wide scope does
not win work — it loses ties and collects items it was never meant to hold.

### 5 Permissions — may, and may not

Both lists, always, and every entry carries a **named boundary**. *May write* is not a permission;
*may write to `output/` inside its own folder* is. An unbounded permission is refused, because
"unbounded" is what an invented one looks like when it is written down honestly.

**The boundary goes in backticks**, and that is a convention rather than a preference — it is what
makes the rule checkable. A `May:` entry with no backticked target has not named its boundary, and
`checks/verify.py` fails the contract for it. One target per entry: two backticked paths on one line
are two permissions that will one day be revoked together by accident.

The *may not* list is not the complement of the *may* list. Silence already means no. What belongs in
*may not* is anything a reader would otherwise assume — the actions adjacent to what it can do, and
the ones that would be natural extensions:

```
May:
  - read every message in `inbox/`
  - write a decision record to `inbox/decided/`
  - move a message to `inbox/done/`
May not:
  - send anything outward, to anyone, ever
  - alter a message's contents
  - act on a system outside this folder
```

**Whoever installs this decides these lists.** Not the operator, not Heimdall, and not whoever wrote
this file. There is no sensible default and inventing one would be the single most damaging thing this
folder could do.

### 6 Outcomes — the closed set it decides between

Every outcome this operator can reach, named, with the condition for each. The set is closed: an item
that fits none of them is a finding about the set, not permission to improvise one.

At least one outcome must be the **escape hatch**, and it must still act. *"Refer to the owner"* is
legitimate; *"refer to the owner"* with no accompanying best-safe-action, and no statement of the
specific thing only the owner can decide, is an abstention wearing a decision's clothes.

That rule applies to **every** outcome that names the owner or a person, not only to the one you
consider the hatch — a second referring outcome is a second place a run can stop working, and the
checker treats them alike.

**These names are this operator's own, and they may collide with Heimdall's five.** An operator is free
to call one of its outcomes `decline`; that is a different word from Heimdall's own `decline`
(`rules.md`'s closed outcome set), which is about whether anything here owns the item at all. A ledger
carries both senses and tells them apart by which block they appear in — a routing block or the
operator's own report. Worth knowing before the first time you grep one and find the other.

### 7 Inbox — where Heimdall places work

One path, and the operator is the only thing that reads it. Placement is a hand-off: Heimdall does not
start this operator and does not wait for it.

### 8 Report — what comes back, and where

What this operator writes when it is done, and where it writes it. An operator that reports nothing
cannot be seen to have run, and an orchestrator with no return path is a switchboard with the lamps
removed.

### 9 Signature — who, when, which version

```
Contract:  intake-inbox
Version:   2
Signed by: <the owner, by name>
Signed on: <date>
Expires:   <date> | none
Supersedes: version 1, signed <date>
```

`Expires: none` is a choice and has to be written. Leaving the line out is the one thing that is not
allowed, because a missing expiry and a deliberate absence of one look identical afterwards.

Heimdall never signs. It can draft every other section and it cannot sign any of them.

---

## No hedges in a rule

A contract's conditions are checked by a script, and these words fail it:

> *use good judgment*, *as appropriate*, *where relevant*, *consider whether*, *use discretion*, *if
> it seems*, *reasonable*, *sensible*, *common sense*, *best effort*

The point is not vocabulary policing. A condition containing one of these has not been decided — it
has been deferred to whoever runs it, which is exactly the deferral an operator exists to eliminate.
Replace it with the threshold you were about to leave out. *"Escalate if the sender is external and
the thread has no project code"* is a rule. *"Escalate where appropriate"* is a wish.

## Versions, expiry and revocation

- **A changed contract is a new version and needs a new signature.** Editing a signed contract in
  place is the whole failure mode this vault exists to prevent: the machinery keeps working and the
  authority behind it quietly stops matching.
- **A contract may carry an expiry.** After it, the operator is not a routing candidate until it is
  signed again. This is for permissions granted for a project, a migration or a season.
- **Revocation is immediate and needs no reason.** The signed copy moves to the vault's revoked set,
  which is kept — a revoked contract is the record of what was once permitted, and deleting it loses
  the only trace that an action was ever authorised.

## What a contract is not

It is not documentation of the operator, not a description of how it works, and not a place to record
intentions. It is the set of statements that decide, mechanically, whether work reaches this operator
and what it may do when it arrives. Anything that does not serve one of those two questions belongs in
the operator's own `README.md`.
