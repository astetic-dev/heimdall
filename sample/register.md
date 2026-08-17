# Register - the `depot-ops` landscape

This is the file the vault holds at `vault/register.md`. It carries the operators that exist and the
version each is expected to be at, and the declarations only the owner can make. Everything else
about an operator is read from its contract, so each fact has one home.

The register says what exists. It does not say what is authorised - the vault decides that, and the
vault is read first.

Landscape owner: D. Whitlock. Register last edited 2026-08-04.

---

## The operators

| operator | expected version |
|---|---|
| `intake-inbox` | 3 |
| `coldwatch` | 3 |
| `bay-stock-hold` | 2 |

## The vault

```
vault/
  register.md                     this file
  signed/
    intake-inbox/
      v2.md                       superseded, kept
      v3.md
    coldwatch/
      v2.md                       superseded, kept
      v3.md
  drafts/
    coldwatch/
      v4.md                       drafted 2026-08-02, unsigned
  revoked/
    (empty)
ledger.md
```

## The owner's declarations

These have no other home. The contracts declare scopes and permissions; the boundary of the landscape
and the duplicate window are the owner's to state, and they are stated here.

**The duplicate window: 72 hours.** Where an origin carries no identifier of its own, a second arrival
counts as the same item only inside 72 hours of the first.

**The origins that arrive at this desk.** An origin listed here means items with that origin reach this
landscape. It says nothing about whether any contract covers them.

| origin | what arrives | its own identifier |
|---|---|---|
| `mailbox/inbound` | messages to the depot intake address | none |
| `mailbox/sent` | copies of messages the owner sent | none |
| `web/contact-form` | submissions from the depot's public contact form | `submission_id` |
| `relay/duty-phone` | notes typed by the duty officer on the out-of-hours phone | none |
| `signal/coldchain-bus` | bay temperature signals | none |
| `signal/dock-door-bus` | door-open signals from the loading bays | none |

**The boundary - what is outside this landscape.** These belong to nobody here, and no clause will be
drafted to admit them. An item from one of them is out of scope for the landscape rather than a gap in
it.

- **The fleet platform**, origin `signal/fleet-telematics`. Vehicle telemetry, driver scoring,
  tachographs, and maintenance of the vehicles. It has its own register at `fleet/register.md` and its
  own operators.
- **Corporate finance systems.** Payroll, invoicing, purchase ledger, banking.
- **The owner's personal correspondence.** Not routed, and not recorded beyond the fact that it arrived.

## The ledger

`ledger.md`, outside the vault, because the vault says who may receive work and the ledger says what was
decided. Append-only: one decision block per item in arrival order, and a correction is a new block
pointing at the old one.
