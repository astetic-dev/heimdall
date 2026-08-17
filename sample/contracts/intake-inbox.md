# Contract - intake-inbox

The signed contract for the `intake-inbox` operator of the `depot-ops` landscape. Drafted from what
the operator declared; signed by the owner. The signed copy lives at
`vault/signed/intake-inbox/v3.md`, and this is that copy.

---

### 1 Purpose

Take every inbound message that reaches the depot intake to exactly one recorded outcome.

### 2 Mission

At the end of a run the intake mailbox holds nothing: every message that arrived has one outcome, one
named rule and one artifact written to this operator's folder, and the only messages waiting on the
owner are the ones the `flag` outcome put in front of them, each with a drafted artifact attached.

### 3 Responsibilities

Accountable for:

- Reading each item placed in its inbox and reaching one outcome from the closed set in §6.
- Producing the artifact that outcome calls for: a card, an update to a card, a reply draft, a file
  note, or a flag with a drafted best guess attached.
- Matching a message against the existing cards in `queue/intake-inbox/cards/` before it opens a new
  one, so a thread that advances tracked work advances the card instead of duplicating it.
- Writing a gap as a gap. An owner the message does not state is written `owner: ?`; a date the
  message does not state is written in the message's own words.
- Appending one line per message to the message log, and writing one run report per batch.

Not accountable for, and a reader would assume otherwise:

- Sending anything. Every reply is a draft. No setting in this contract lets this operator send.
- The outbound pass. A copy of a message the owner sent is not this operator's item, even though it
  sits in the same mailbox. Nothing in this contract closes a card from sent mail.
- Making the choice a message asks for. It can write the options onto a card; choosing between them
  is the owner's.
- Telemetry. A reading, a sensor id, a band, an excursion: it records the sentence that contains them
  and takes no position on the equipment.
- Keeping the work board current. It puts cards in; nothing here sweeps, reprioritises or closes them.
- Turning a stated urgency into a priority. A stated urgency is copied onto the card as quoted text.

### 4 Scope

An item is in scope when A1 and A2 and A3 all hold, or when A4 holds.

- A1 - `Origin:` is one of `mailbox/inbound`, `web/contact-form`.
- A2 - the item carries a `From:` line whose local part is not one of `no-reply`, `noreply`,
  `alerts`, `monitor`, `bus`.
- A3 - the body contains at least one of: (i) a request directed at the owner, being a question
  addressed to the owner or an imperative naming the owner as the party to act; (ii) a commitment
  stated by the sender or by the owner, being a future action with a stated actor; (iii) a sentence
  naming one of the work streams in §4a.
- A4 - `Origin:` is `relay/duty-phone`, and the item carries a `typed_by:` field naming a person.

Declared out of scope, by name:

- `Origin: mailbox/sent` - a copy of an outgoing message. No clause here covers it.
- an `Origin:` beginning `signal/` - a machine channel. Prose in the body does not bring it in.
- an item satisfying none of A3(i), A3(ii), A3(iii), whatever its origin, unless A4 holds.

#### 4a Work streams

The names that satisfy A3(iii). The list is closed; a name not on it is not a work stream.

`depot-collections`, `depot-maintenance`, `depot-reporting`, `cold-chain-quality`,
`contractor-liaison`

### 5 Permissions

May:

- read every item placed in `queue/intake-inbox/in/`
- write one decision record per item to `queue/intake-inbox/decided/`
- write proposed cards to `queue/intake-inbox/cards/`
- write reply drafts to `queue/intake-inbox/drafts/`
- append one line per item to `queue/intake-inbox/report/messages.jsonl`
- write one run report per batch to `queue/intake-inbox/report/`
- overwrite the single stable pointer `queue/intake-inbox/report/latest.md`
- move a finished item to `queue/intake-inbox/in/done/`
- read the answers the owner has already given, at `queue/intake-inbox/facts.md`, read-only

May not:

- send a message outward, to any address, by any transport, at any confidence
- alter the text of an item under `queue/intake-inbox/in/`
- rewrite a line already appended to `queue/intake-inbox/report/messages.jsonl`
- write anywhere outside `queue/intake-inbox/`
- read or write another operator's queue, `queue/coldwatch/` included
- write to `vault/`, to `vault/register.md`, or to `ledger.md`
- open a card naming a work stream that is not in §4a
- write a value into a card's owner field or date field that the item does not state
- set a card's status to done
- act on an item whose `Origin:` is not one of the origins named in §4

### 6 Outcomes

Seven, and the set is closed. When more than one condition is satisfied, the outcome lower in this
list wins.

- `noise` - the `From:` local part is one of `no-reply`, `noreply`, `alerts`, `monitor`, `bus`, and
  the body names no work stream in §4a and no card id; files the item and counts it
- `file` - the body names a work stream in §4a and contains no request directed at the owner and no
  commitment; writes a one-line note into the run report and files the item
- `reply` - the body asks a question whose answer is written in `queue/intake-inbox/facts.md`, and
  answering it states no future action by the owner; writes the reply as a draft
- `update` - the body names a card id present in `queue/intake-inbox/cards/`, or its subject repeats
  the title of a card present there, and it states a change to that card's status, date or owner;
  rewrites that card's latest-update line and appends one log line
- `card` - the body states a piece of work with a done-moment, and no card in
  `queue/intake-inbox/cards/` matches it; writes the card in the sender's own words
- `decline` - the body asks the owner for something whose subject is not a work stream in §4a, and
  names no card id; writes the refusal as a draft
- `flag` - any of: the body contains a request directed at the owner and names no work stream in §4a;
  two or more cards in `queue/intake-inbox/cards/` match the item; the body refers to an earlier
  message that is not in this operator's queue; writes the outcome it would otherwise have reached,
  writes that outcome's artifact as a draft, and states in one sentence the single thing only the
  owner can settle

`flag` is the escape hatch and it still acts. A flag carrying no drafted artifact is a failed run,
and so is one that names no specific question for the owner.

### 7 Inbox

`queue/intake-inbox/in/`

One path, and this operator is the only thing that reads it. Placement is a hand-off: the item and
its decision record arrive together, and nothing starts this operator or waits for it.

### 8 Report

- `queue/intake-inbox/report/messages.jsonl` - one appended line per item: timestamp, origin, sender,
  subject, outcome, the rule that fired, the card id where one was opened. Append-only, and this is
  the durable record.
- `queue/intake-inbox/report/run-<date>-<nn>.md` - one file per batch: what was carded, what was
  drafted, what was filed, and the flag list.
- `queue/intake-inbox/report/latest.md` - overwritten with the most recent run report, so the owner
  has one stable path to open.

### 9 Signature

```
Contract:   intake-inbox
Version:    3
Signed by:  D. Whitlock, owner of the depot-ops landscape
Signed on:  2026-07-06
Expires:    none
Supersedes: version 2, signed 2026-02-11
```
