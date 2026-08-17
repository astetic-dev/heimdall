# The vault

The vault answers one question, once per run, per operator: **may this operator receive work today?**
It is the mechanism behind the gate `AUTHORITY CHECKED` in phase 2, and it is the reason routing can be
refused rather than merely regretted. `contract.md` fixes what a contract says; this file fixes where it
lives, how it is checked, and what happens when the check fails.

## 1 The layout

A plain directory beside the machinery. Contracts are markdown with the nine sections from
`contract.md`; the vault adds no fields to them.

```
vault/
  register.md
  signed/
    <operator>/
      v1.md
      v2.md
  revoked/
    <operator>/
      v2.md
  drafts/
    <operator>/
      v3.md
ledger.md
```

- `register.md` — the operators that exist and the version each is expected to be at; one file, so a
  single read answers *who is out there*.
- `signed/<operator>/v<n>.md` — one file per version, versions sitting side by side, so a superseded
  version stays readable and nothing is ever edited in place.
- `revoked/<operator>/v<n>.md` — a move, not a delete; the copy is the only record that an action was
  once authorised.
- `drafts/<operator>/v<n>.md` — unsigned drafts held outside `signed/` entirely, so *is it signed* is a
  question about location and not a question about reading the file.
- `ledger.md` — outside the vault, because the vault says who may receive work and the ledger says what
  was decided; keeping them apart means appending a decision never touches authority.

The register carries the operator name and the expected version, and nothing else. Everything else is
read from the contract itself, so **each fact has exactly one home and there is nothing for drift to
happen between.**

## 2 What the vault check does

Four checks per operator listed in the register, in order, and the first failure ends the sequence for
that operator. The register is an index of names; candidacy is decided here, so no operator is admitted
as a candidate before its file has passed all four.

| | check | how it fails | report |
|---|---|---|---|
| V1 | `signed/<operator>/v<expected>.md` is present | the file is absent | *`<operator>`: no signed contract at v`<n>`; excluded* |
| V1r | the same path is not shadowed by a copy under `revoked/` | the version sits under `revoked/` | *`<operator>`: v`<n>` revoked on `<date>`; excluded* |
| V2 | section 9 carries a signer name and a signed-on date, both filled | either line is empty | *`<operator>`: contract present, unsigned; excluded* |
| V3 | the `Version:` line inside the file equals the register's expected version and equals the filename | any of the three disagree | *`<operator>`: version mismatch, register `<n>`, file `<m>`; excluded* |
| V4 | there is no expiry line, or its date is not before the run's date | the expiry date has passed | *`<operator>`: contract expired `<date>`; excluded* |

Revocation needs no check of its own — a revoked file is not under `signed/`, so V1 catches it, and V1r
exists only to make the report name the revocation instead of reporting an absence. **Every failure
names the operator and removes it from the candidate list**, and the gate then holds the whole list, so
the exclusions are on the page before any Scope is matched.

An exclusion is not an outcome. It becomes one only through the routing table: if the excluded operator
held the only Scope covering the item, R6 in `routing.md` turns that into a `hold`.

## 3 Versions

A changed contract is a new version needing a new signature, and the old version is kept — that rule is
`contract.md`'s, and the layout above is what makes obeying it the easy path. Version numbers are
integers, ascending, never reused.

**The register points at a version the vault does not have.** V1 fails. The report names both the
expected version and the versions actually present, and the operator is excluded. Falling back to the
highest signed version present is forbidden: the register names the authoritative version, and choosing
a different one is widening authority by arithmetic.

**The vault holds a newer unsigned draft beside a signed older one.** The draft is under `drafts/`,
where the check does not look, so the signed older version is authoritative and routing continues to it
unchanged. A run notes once that a draft is waiting, so the owner knows a signature is outstanding — and
never treats the draft's content as covering an item. A draft that has been placed under `signed/`
without its signature lines filled fails V2, and the register is not consulted to rescue it.

## 4 Expiry and revocation

An expiry is a date line in the signature block. **Expired means the expiry date is before the date of
the run**, and its effect is that the operator is not a candidate until it is signed again. Re-signing
is a new version, never an edited date — editing the date in place is exactly the silent drift that
versions exist to prevent. Whether a contract carries an expiry at all is the owner's to declare.

Revocation is immediate and needs no reason. The signed file moves from `signed/<operator>/` to
`revoked/<operator>/`, and a `Revoked on <date>` line is appended below the signature. That append is
the only writing the vault permits inside a contract, and it happens on the revoked copy, never on a
file under `signed/`. The revoked copy is kept: **a revoked contract is the only record that an action
was once authorised**, and deleting it deletes the history of a permission rather than the permission.
Revocation is the owner's act. Heimdall does not sign, so it does not unsign.

An item that would have routed to a revoked operator is reported as `hold` under R6 — not `decline`,
because the work still belongs in this landscape, and not a route to a neighbour whose Scope nearly
covers it, because that is widening. The `Missing:` line names the operator, the revoked version and its
revocation date, cites the path of the revoked file so the owner can read what was once permitted, and
carries the drafted clause a new contract would need.

## 5 The signing flow

1. The operator declares itself. Heimdall drafts sections 1 to 8 from that declaration and writes
   section 9 with the signer and date lines present and empty.
2. The draft is written to `drafts/<operator>/v<n>.md` and presented in full.
3. The owner fills the signer name and the date.
4. The file moves to `signed/<operator>/v<n>.md`, and the register's expected version is set to `<n>`.

So **signed means two things at once: the signature lines are filled in, and the file sits under
`signed/`.** Step 4 is the effect of the signature, which is why a signature is never a thing a run can
grant itself by writing a line.

Be plain about what that is worth. A typed name is a record of intent, not a cryptographic proof —
anyone with write access to the folder can type a name, and this file will not pretend otherwise. What
it is nonetheless good for: authority becomes a dated, authored, diffable artifact, so widening a
permission requires somebody to type it and leaves a trace; a routing decision has a specific version to
point at; and *we assumed we could* turns into a question with a checkable answer. Where an installation
needs proof instead of a record — a signed commit, a detached signature, an access-controlled path —
that is the owner's to declare and to add.

Heimdall never fills a Permissions list from what the surrounding tooling happens to allow. Ambient
capability is not consent (`contract.md`), and the boundaries in that section come from the owner.

## 6 What the vault protects against

| the failure | what catches it |
|---|---|
| machinery that keeps working after its authority stopped matching | versions and expiry: a change forces a new file and a new signature, so the drift shows up as an exclusion instead of passing unseen |
| an operator that grew a second job | the Scope check: work outside the declared conditions never reaches it, and the resulting `hold` is the report that the second job exists |
| a permission assumed because the tooling allowed it | signature plus silence-is-no: nothing routes on a capability, only on a condition somebody signed |

And what it does not protect against, said out loud so nobody is surprised by it: a Scope written as
prose still makes routing a guess (`contract.md` §4), an owner who signs without reading has signed
anyway, and a register nobody maintains points at operators that no longer exist. **The vault makes
authority checkable. It does not make authority correct** — it only guarantees that when the authority is
wrong, the wrongness has a date, an author and a file.
