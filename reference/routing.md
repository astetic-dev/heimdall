# Routing

Phase 3 MATCH turns one recorded item and a list of authorised operators into one outcome carrying one
rule id. `rules.md` fixes the phases, the gates, the outcome set and the four rungs of the ladder. This
file is the procedure a run follows inside that phase, and the numbering the rule ids come from.

Nothing below reads an unsigned contract. Phase 2 has already excluded every operator without current
authority (`the-vault.md`), and an excluded operator is not a candidate anywhere in this file.

## 1 Matching an item against a declared Scope

A Scope is a set of conditions that can be evaluated (`contract.md` §4). Matching runs one condition at
a time, per candidate, and each condition gets one of three verdicts:

| verdict | meaning |
|---|---|
| `met` | the item carries the fact the condition names, and it satisfies the condition |
| `not met` | the item carries the fact, and it does not satisfy the condition |
| `unknown` | the item does not carry the fact at all |

Read the item in a fixed order, so two runs over one item build the same table:

1. **origin** — where it arrived from, as recorded at intake
2. **form** — what kind of thing arrived: a message, a form submission, a signal, a file
3. **declared fields** — the named fields the item carries, with their values
4. **body** — only for the facts a condition names, under the name the condition uses

Step 4 is the discipline of this whole file. A condition that names a project code sends you into the
body looking for a project code, and for nothing else.

**A Scope covers the item when every one of its conditions is `met`.** One `not met` and it does not
cover it. One `unknown` and it does not cover it either — a partial match is not a match. A partial
match is written down with the condition and the absent fact named, because that is the material a
`hold` is made of.

The coverage table goes on the page before any rule fires:

| candidate | condition | read from | verdict |
|---|---|---|---|
| ops-signals | origin is the platform channel | origin | met |
| ops-signals | the body names a service on the service list | body | met |
| intake-inbox | origin is the shared mailbox | origin | not met |
| billing-queue | the item carries a purchase-order reference | declared fields | unknown |

**The Scope covers this item** is a statement about conditions. **This item resembles what that
operator usually gets** is a statement about the operator's history — and history is not a condition. It
cannot be read off the item, it is not in the contract, and it has no verdict, so it never creates a
candidate and never breaks a tie. An operator that has handled forty items like this one, and whose
Scope has an `unknown` verdict on the forty-first, is not a candidate for the forty-first.

## 2 The routing table and its rule ids

A rule is four things: an **id**, a **condition** evaluable against the coverage table, one **outcome**
from the closed set, and the **fields** its decision block must carry. A rule contains no hedge; a rule
that would need one has not been written yet.

- ids are `R<n>`, with a lowercase letter for a rung of one rule (`R4a`)
- rules are evaluated in id order and **the first rule whose condition is met fires** — precedence is
  total, so two runs over one item land on one rule
- one id per decision block; a `split` writes one block per part, each with its own id
- an id is never reused. A withdrawn rule keeps its row, marked withdrawn with the date, because
  ledger entries point at it
- the table carries a version, and reordering rows makes a new version

The table below shows the shape. **Which operators exist, and where the landscape ends, is the owner's
to declare — so what the rows say is the owner's too.**

| id | condition | outcome | block carries |
|---|---|---|---|
| R1 | the item's origin identifier equals that of a ledgered decision | `duplicate` | Linked |
| R2 | the item carries two separately actionable requests, each covered by exactly one contract, and not the same contract | `split` | one block per part, both Linked |
| R3 | exactly one candidate's Scope covers the item | `route` | Owner, Contract, Placed |
| R4a | two or more cover it, and one candidate's condition set contains every condition of each other candidate plus at least one more | `route` to that one | Owner, Contract, Placed |
| R4b | tied at R4a, and exactly one candidate's Purpose sentence names the item's recorded form | `route` to that one | Owner, Contract, Placed |
| R4c | tied at R4b, and exactly one candidate declares an Outcome whose condition the item meets | `route` to that one | Owner, Contract, Placed |
| R4d | tied at R4c | `hold` | Missing: both candidates, and the condition that would separate them |
| R5 | the item's origin is outside the landscape boundary the owner declared | `decline` | Reason |
| R6 | the only Scope covering the item belongs to an operator excluded at phase 2 | `hold` | Missing: the operator, the authority failure, the drafted clause |
| R6d | the only Scope covering the item is in an **unsigned draft version** of a contract whose earlier version is signed | `hold` | Missing: the draft version, and that the outstanding item is a signature rather than a clause |
| R7 | no Scope covers the item, and a candidate has **every other condition met** with exactly one `unknown` | `hold` | Missing: the condition, and the fact the item does not carry |
| R8 | no Scope covers the item, and no candidate is one `unknown` away from covering it | `hold` | Missing: the clause no contract has, and the drafted clause |

**Why R6d and the R7/R8 split are worded that way.** Both were found by building the fixture rather
than by writing the table, and both are cases where a `hold` would otherwise say something untrue.

R6d exists because the common authority failure is not a missing operator — it is a **signed version
sitting beside an unsigned newer one**, where the clause covering the item is in the draft. Without
R6d that lands in R8, whose `Missing` reads *nobody wrote this clause* when somebody wrote it and did
not sign it. The owner needs to know they have a signature to give, not a clause to draft.

R7 is restricted to a candidate that is **one `unknown` away** from covering the item. The looser
wording — *at least one condition is unknown* — is satisfied by almost every uncovered item, because
a fact the item simply does not carry is `unknown` too. So R7 swallowed R8 and every hold reported a
near-miss.

Two positions in that order are load-bearing. R1 sits at the top so a second arrival is never placed
twice. R5 sits above the three holds so an item from outside the landscape is declined before the
machinery starts drafting a clause to admit it.

## 3 The discard

The item's claim about its own urgency and its own owner is recorded and then not used: a subject line
shouting, a severity field, a sender asserting whose this is, a body sentence naming the team that
should handle it.

**A discard can be checked; a weight can be argued.** A checker reads the fired rule's condition and
confirms that no field quoted on the `Claimed:` line appears in it — that is a yes or a no. A weight of
one fifth on the sender's assertion cannot be read off the page at all, and every disputed routing
turns into an argument about the number instead of an argument about the rule.

The discard falls on the assertion, not on the substrate it arrived in. A Scope condition may read the
subject line for a project code, because that is a fact in a field. No rule reads the subject line for
emphasis. `Re: [PRJ-14] URGENT — for Ops` yields one project code, and discards the shout and the
hand-off both.

A run shows the discard in two marks. The `Claimed:` line carries the stated urgency and stated owner
verbatim, or `none stated` when the item asserts neither — blank cannot be told apart from forgotten.
Then the fired rule's condition, already on the page, quotes none of it.

## 4 What you may read, and what you may not infer

> **A reading is a fact that a Scope condition or a routing rule names. A judgment is a conclusion that
> appears in some operator's Outcomes section (`contract.md` §6). Heimdall reads the first and never
> reaches the second.**

| the item | reading | judging |
|---|---|---|
| a signal from the platform channel about a failed nightly job | origin is the platform channel; the body names a service on the service list; no purchase-order reference | this is a storage fault, it is a bad one, and the job wants restarting |
| a form submission asking for a refund and reporting a broken part | origin is the public contact form; the body carries an order id; two separately actionable requests | the refund is owed, the part is under warranty, and the answer is yes |
| a supplier document with an amount and no purchase-order reference | form is a file; an amount field is present; the purchase-order condition is `unknown` | the amount is wrong by the delivery fee and the document should be rejected |

There are two ways to fail here and the second is worse. Reading too little routes on the subject line
and misses that the Scope needed the origin — the coverage table shows the hole. Reading too much
arrives at the domain answer first and then picks the operator that agrees with it, and **that failure
looks like a correct routing** while the decision has already been taken away from its owner.

R4c is the single place a run touches an Outcomes section, and the boundary there is thin: it checks
that a matching outcome **exists**. It never records which outcome would fire, and never writes one into
the block.

## 5 The ladder in practice

Narrowness is measured in items admitted, not in words written. On nested condition sets that means
**the narrower Scope is the one with more conditions**, because each further condition admits fewer
items.

**R4a — narrower wins.** A form submission is covered by two candidates. `contact-triage` declares
*origin is the public contact form*. `orders-desk` declares *origin is the public contact form* and
*the body carries an order id*. `orders-desk` has every condition of the other plus one, so it takes
it: R4a.

**R4b — the purpose names the kind.** A monitoring signal is covered by `ops-signals` and
`release-calendar`, and neither condition set nests inside the other. The Purpose sentences are *triage
platform monitoring signals* and *keep the release calendar current*. Exactly one names the item's
recorded form, so R4b routes to `ops-signals`. Both naming it, or neither, leaves the tie standing.

**R4c — one declares an outcome for it.** A delivery bounce ties at R4b. One candidate's Outcomes set
holds an outcome whose condition this item meets — *a bounce with no reply-to* — and the other's holds
none. R4c routes to the first. The run writes `R4c` and the operator; it does not write the outcome.

**R4d — it does not resolve.** An inbound message is covered by two candidates. Neither condition set
nests, both Purposes name a message, both declare an outcome whose condition it meets. R4d: `hold`,
both candidates named, and `Missing:` carries one condition one of the two contracts could add so the
item falls to exactly one — drafted, unsigned.

Picking one to keep things moving is forbidden, and so is every polite version of it: the operator that
has handled items like this before (resemblance, §1), the one with the lighter queue, the one whose
owner is on shift, the one the sender named (discarded, §3). **A tie is a fact about the contracts, and
the remedy for it is a signature.**

## 6 `split` — when an item is two pieces of work

Three conditions, all met, or it is not a split:

1. **Separately actionable** — delete either request and the other still stands as work.
2. **Different owners** — each part is covered by exactly one contract, and not the same one.
3. **Quotable** — each part is a contiguous span of the verbatim record, so each block quotes the item
   instead of summarising it.

Condition 3 is what keeps `split` rare. Each failure has a defined landing:

| what fails | what the item actually is | what the run does |
|---|---|---|
| 1 | one request with its context, or two topics in one sentence | route the whole item by the table |
| 2 | one owner, two paragraphs | route once |
| 3 | a split you would have to write yourself | route the whole item — a paraphrased part is a domain judgment |

**A split never resolves a tie.** Two candidates for one piece of work is R4, not R2. That is the
commonest over-use, and the tell is that the two parts carry the same content and differ only in which
operator they were pointed at.

The number of parts equals the number of quotable separately actionable requests. Three parts is legal.
*The item and its background* is not two parts.

## 7 `duplicate`

The same item arriving twice — the item, not the subject, and not the event underneath it.

It is a duplicate when the origin identifier equals that of a ledgered decision: a message id, a
submission id, a ticket key. Where the origin carries no identifier, all three of these hold: same
origin, a body identical to the ledgered verbatim record, and arrival inside the window the owner
declares.

It is not a duplicate when:

- a thread receives a follow-up — new body, new item
- a reminder arrives about a routed item — new item, and a Scope condition may name the reference
- the same event is reported through a second channel — two items, decided separately, because merging
  them is a domain judgment
- a resend carries one added line — the body differs, so the identity test fails

A duplicate is linked and not placed again, and the ledger takes a new entry (`rules.md` forbids
editing the old one). A duplicate of an item whose first outcome was `hold` is still a duplicate, linked
to that hold: arriving twice adds no authority.
