#!/usr/bin/env python3
"""verify.py - turn Heimdall's gates into exit codes.

Two things get checked, because two things can be wrong:

    python checks/verify.py --contract sample/contracts/intake-inbox.md
    python checks/verify.py --decisions run/decisions.md
    python checks/verify.py --selftest

A contract that fails is an operator with no authority. A decision that fails is
a routing that cannot be audited. Exit 0 when every gate passes, 1 otherwise.
Warnings do not fail a run; they are the checks a script cannot settle.

Stdlib only. ASCII only, so it survives being pasted anywhere.
"""

import argparse
import datetime
import re
import sys

OUTCOMES = ("route", "split", "duplicate", "hold", "decline")

# The nine required sections of a contract, per reference/contract.md.
SECTIONS = (
    "Purpose", "Mission", "Responsibilities", "Scope",
    "Permissions", "Outcomes", "Inbox", "Report", "Signature",
)

# The rule the brief itself makes testable: "use good judgment" is not a rule.
HEDGES = (
    "use good judgment", "use good judgement", "good judgment", "good judgement",
    "as appropriate", "where appropriate", "if appropriate",
    "where relevant", "if relevant",
    "consider whether", "use discretion", "at your discretion",
    "if it seems", "as needed", "as required",
    "reasonable", "sensible", "common sense", "best effort",
    "etc.", "and so on",
)

# Words that make an outcome an abstention unless something else is on the line.
REFERRAL = ("owner", "human", "escalate", "escalation", "refer", "person")

# A scope has to be evaluable, so it needs at least one condition-shaped word.
CONDITION_WORDS = (
    "whose", "where", "with", "from", "containing", "contains", "matching",
    "matches", "if ", "when ", "that ", "any ", "declared", "named",
)

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}\b")
FIELD_RE = re.compile(r"^([A-Z][A-Za-z]*)\s*:\s*(.*)$")
SIG_FIELD_RE = re.compile(r"^([A-Za-z][A-Za-z ]*?)\s*:\s*(.*)$")
HEADING_RE = re.compile(r"^###\s+(.*\S)\s*$")
BACKTICK_RE = re.compile(r"`[^`]+`")
EMPHASIS_RE = re.compile(r"[*_]{1,3}")


def strip_emphasis(line):
    """Markdown bold and italics are presentation, not structure. A contract
    with **May:** must read the same as one with May: - a checker that insists
    on plain text is imposing a convention the doctrine never stated."""
    return EMPHASIS_RE.sub("", line)

REQUIRED_BY_OUTCOME = {
    "route": ("Owner", "Rule", "Contract", "Placed"),
    "split": ("Owner", "Rule", "Contract", "Placed", "Linked"),
    "duplicate": ("Rule", "Linked"),
    "hold": ("Rule", "Missing"),
    "decline": ("Rule", "Reason"),
}


# --------------------------------------------------------------------------
# Contracts
# --------------------------------------------------------------------------

def split_sections(text):
    """Map a contract's section names to their body text."""
    found = {}
    current = None
    buf = []
    for line in text.splitlines():
        head = re.match(r"^#{1,4}\s*(?:\d+\s+)?([A-Za-z][A-Za-z ]*?)\s*(?:-.*)?$", line)
        name = head.group(1).strip() if head else None
        if name and name in SECTIONS:
            if current:
                found[current] = "\n".join(buf)
            current = name
            buf = []
            continue
        if current:
            buf.append(line)
    if current:
        found[current] = "\n".join(buf)
    return found


def hedges_in(text):
    low = text.lower()
    return sorted({h for h in HEDGES if h in low})


def bullets(text):
    """Items in a list. A markdown table row counts - a contract is free to
    present its outcomes as a table, and reading only dashes would silently
    report a well-formed table as no outcomes at all."""
    out = []
    for line in text.splitlines():
        s = strip_emphasis(line).strip()
        if s.startswith(("-", "*", "+")) and len(s) > 2:
            out.append(s[1:].strip())
        elif s.startswith("|") and s.count("|") >= 2:
            cells = [c.strip() for c in s.strip("|").split("|")]
            if not cells or set("".join(cells)) <= set("-: "):
                continue                      # separator row
            if cells[0].lower() in ("outcome", "name", "when", "condition"):
                continue                      # header row
            out.append(" - ".join(c for c in cells if c))
    return out


def may_lists(perm_text):
    """Return (may, may_not) lists from a Permissions section."""
    may, may_not, target = [], [], None
    for raw in perm_text.splitlines():
        s = strip_emphasis(raw).strip()
        low = s.lower().rstrip(":").strip()
        if low in ("may", "may do", "permitted"):
            target = may
            continue
        if low in ("may not", "must not", "not permitted", "forbidden"):
            target = may_not
            continue
        if s.startswith(("-", "*", "+")) and len(s) > 2 and target is not None:
            target.append(s[1:].strip())
    return may, may_not


def check_contract(text, today=None):
    fails, warns = [], []
    sec = split_sections(text)

    missing = [s for s in SECTIONS if s not in sec or not sec[s].strip()]
    if missing:
        fails.append(
            "C1 SECTIONS: missing or empty: %s. 'N/A' is legal, blank is not - "
            "blank cannot be told apart from forgotten" % ", ".join(missing)
        )

    purpose = sec.get("Purpose", "").strip()
    if purpose:
        if len(re.findall(r"[.!?](\s|$)", purpose)) > 1:
            fails.append(
                "C2 ONE-TASK: Purpose is more than one sentence - one task, one "
                "sentence, or this is two operators"
            )
        elif re.search(r"\b(and|plus|also)\b", purpose, re.I):
            warns.append(
                "C2 ONE-TASK: Purpose joins clauses with 'and' - check that this "
                "is one task described, not two tasks admitted"
            )

    # The load-bearing gate. Hedges are checked where a decision is made, not
    # in the prose sections that explain the operator to a reader.
    for name in ("Scope", "Permissions", "Outcomes"):
        found = hedges_in(sec.get(name, ""))
        if found:
            fails.append(
                "C3 NO-HEDGE: %s contains %s - a condition with a hedge in it "
                "has not been decided, it has been handed to whoever runs it"
                % (name, ", ".join(repr(h) for h in found))
            )

    may, may_not = may_lists(sec.get("Permissions", ""))
    if sec.get("Permissions", "").strip() and not may:
        fails.append(
            "C4 BOUNDED: Permissions has no 'May:' list - silence is no, so a "
            "contract with no May list grants nothing and cannot be routed to"
        )
    if not may_not and sec.get("Permissions", "").strip():
        warns.append(
            "C4 BOUNDED: no 'May not:' list - silence already means no, but the "
            "adjacent actions a reader would assume belong there explicitly"
        )
    for entry in may:
        if not BACKTICK_RE.search(entry):
            fails.append(
                "C4 BOUNDED: permission %r names no boundary in backticks - "
                "'may write' is not a permission, 'may write to `output/`' is"
                % (entry[:60])
            )
        elif len(BACKTICK_RE.findall(entry)) > 1:
            warns.append(
                "C4 BOUNDED: permission %r names more than one target - two "
                "permissions on one line get revoked together by accident"
                % (entry[:60])
            )

    scope = sec.get("Scope", "")
    if scope.strip() and not any(w in scope.lower() for w in CONDITION_WORDS):
        warns.append(
            "C5 EVALUABLE: Scope reads as description rather than conditions - "
            "could two people disagree about whether an item is in scope?"
        )

    outs = bullets(sec.get("Outcomes", ""))
    if len(outs) < 2:
        fails.append(
            "C6 OUTCOMES: fewer than two outcomes listed - an operator with one "
            "outcome is not deciding anything"
        )
    else:
        hatch = [o for o in outs if any(r in o.lower() for r in REFERRAL)]
        if not hatch:
            warns.append(
                "C7 ESCAPE-ACTS: no outcome mentions the owner - every operator "
                "needs an escape hatch, and it must still act"
            )
        for o in hatch:
            body = re.split(r"[-:,;]| and ", o, maxsplit=1)
            if len(body) < 2 or len(body[1].strip()) < 12:
                fails.append(
                    "C7 ESCAPE-ACTS: escape hatch %r refers and stops - it must "
                    "carry a best safe action and the specific thing only the "
                    "owner can decide" % (o[:60])
                )

    sig = sec.get("Signature", "")
    if sig.strip():
        # Parse the signature as fields, not as prose. A date loose in the
        # section is not a signing date, and an empty "Signed by:" is exactly
        # what an unsigned draft looks like - so both must be read per field.
        sf = {}
        for line in sig.splitlines():
            m = SIG_FIELD_RE.match(strip_emphasis(line).strip())
            if m:
                sf[m.group(1).strip().lower()] = m.group(2).strip()

        if "signed by" not in sf:
            fails.append("C8 SIGNED: no 'Signed by' line - only the owner signs")
        elif not sf["signed by"]:
            fails.append(
                "C8 SIGNED: 'Signed by' is empty - an empty signature line is "
                "what an unsigned draft looks like, and it is not a signature"
            )
        elif re.search(r"heimdall", sf["signed by"], re.I):
            fails.append(
                "C8 SIGNED: Heimdall appears as the signatory - it drafts every "
                "section and signs none of them"
            )

        if "signed on" not in sf:
            fails.append("C8 SIGNED: no 'Signed on' line")
        elif not DATE_RE.match(sf["signed on"]):
            fails.append(
                "C8 SIGNED: 'Signed on' is %r, not a date - an undated signature "
                "cannot be checked against a version or an expiry"
                % (sf["signed on"] or "empty")
            )

        if not re.match(r"\d+$", sf.get("version", "")):
            fails.append(
                "C8 SIGNED: no version number - a changed contract is a new "
                "version and needs a new signature"
            )

        if "expires" not in sf:
            fails.append(
                "C9 CURRENT: no Expires line - 'Expires: none' is a choice and "
                "has to be written, because a missing expiry and a deliberate "
                "absence of one look identical afterwards"
            )
        else:
            val = sf["expires"]
            if DATE_RE.match(val):
                if today and val < today:
                    fails.append(
                        "C9 CURRENT: expired on %s - the operator is not a "
                        "routing candidate until it is signed again" % val
                    )
            elif val.lower() != "none":
                fails.append(
                    "C9 CURRENT: Expires is %r - it is a date or the word 'none'"
                    % val
                )
    return fails, warns


# --------------------------------------------------------------------------
# Decisions
# --------------------------------------------------------------------------

class Decision(object):
    def __init__(self, title, line_no):
        self.title = title
        self.line_no = line_no
        self.fields = {}

    def get(self, name):
        return (self.fields.get(name) or "").strip()


def parse_decisions(text):
    out, current, in_fence = [], None, False
    for i, raw in enumerate(text.splitlines(), 1):
        line = raw.rstrip()
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        head = HEADING_RE.match(line)
        if head:
            current = Decision(head.group(1), i)
            out.append(current)
            continue
        if current is None or not line.strip():
            continue
        f = FIELD_RE.match(line)
        if f:
            current.fields[f.group(1)] = f.group(2)
        elif line.startswith("#"):
            current = None
    return out


def check_decision_document(text):
    """Report-level checks over a file of decisions."""
    warns = []
    fenced, in_fence = [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            fenced.append(line)
    joined = "\n".join(fenced)
    if re.search(r"^\s*Outcome\s*:\s*\S", joined, re.M):
        warns.append(
            "D7 FENCED: a decision block sits inside a code fence, where this "
            "checker cannot see it. The template in rules.md is fenced because "
            "it is being shown; a real decision is not fenced, or it is "
            "invisible to every check below"
        )
    return warns


def check_decision(d):
    fails, warns = [], []
    outcome = d.get("Outcome").lower()

    if outcome not in OUTCOMES:
        fails.append(
            "D1 OUTCOME: %r is not one of %s - the set is closed"
            % (d.get("Outcome") or "<missing>", ", ".join(OUTCOMES))
        )
        return fails, warns

    for field in REQUIRED_BY_OUTCOME[outcome]:
        if not d.get(field):
            fails.append(
                "D2 FIELDS: outcome %s requires %s - a block missing a field "
                "its outcome needs is a decision that never happened"
                % (outcome, field)
            )

    claimed = d.get("Claimed")
    if not claimed:
        fails.append(
            "D3 DISCARD: no Claimed field - what the item says about its own "
            "urgency and owner is recorded and then not used, and a reader has "
            "to see that it was not the reason"
        )
    elif "not used" not in claimed.lower():
        fails.append(
            "D3 DISCARD: Claimed is recorded but not marked unused - a discard "
            "can be checked, a weighting can be argued"
        )

    if outcome == "hold":
        miss = d.get("Missing")
        if miss and len(re.split(r";| and | propose", miss, maxsplit=1)) < 2:
            fails.append(
                "D4 HOLD-PROPOSES: Missing names a gap and stops - hold is not "
                "an abstention, so it carries the clause it lacks and the "
                "clause it proposes"
            )

    if not d.get("Decided"):
        fails.append("D5 LEDGERED: no timestamp - an undated decision cannot be ordered")

    if not d.get("Origin"):
        warns.append("D6 ORIGIN: no origin recorded - the item cannot be traced back")

    return fails, warns


# --------------------------------------------------------------------------
# Driving
# --------------------------------------------------------------------------

def report(rows, label):
    fails = warns = 0
    for name, f, w in rows:
        fails += len(f)
        warns += len(w)
        status = "FAIL" if f else ("warn" if w else "ok")
        print("%s  %s" % (status.ljust(4), name))
        for m in f:
            print("      FAIL  %s" % m)
        for m in w:
            print("      warn  %s" % m)
    print("\n%s: %d failures, %d warnings" % (label, fails, warns))
    return 1 if fails else 0


def run_contract(path, today):
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    f, w = check_contract(text, today)
    return report([(path, f, w)], path)


def run_decisions(path):
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    ds = parse_decisions(text)
    doc_warns = check_decision_document(text)
    if not ds:
        for m in doc_warns:
            print("warn  %s" % m)
        print("%s: no decision blocks found" % path)
        return 1
    rows = []
    for d in ds:
        f, w = check_decision(d)
        rows.append(("line %d  %s" % (d.line_no, d.title), f, w))
    if doc_warns:
        rows.append((path, [], doc_warns))
    return report(rows, path)


# --------------------------------------------------------------------------
# Fixtures. The selftest is the contract: change a rule and one must move.
# --------------------------------------------------------------------------

GOOD_CONTRACT = """
## 1 Purpose
Decide what happens to every message that arrives in the shared inbox.

## 2 Mission
No message is still unread at the end of the day it arrived.

## 3 Responsibilities
Accountable for: filing, drafting a reply, opening a card.
Not accountable for: sending anything, or deciding what a project costs.

## 4 Scope
An inbound email whose recipient is the shared address, from any sender.

## 5 Permissions
May:
  - read every message in `inbox/`
  - write a decision record to `inbox/decided/`
May not:
  - send anything outward, to anyone
  - alter the text of a message

## 6 Outcomes
- filed - the thread has a card already, so it is attached and closed
- drafted - a reply is written to `inbox/drafts/` and left for review
- to the owner - a draft is written and the owner decides whether the date slips

## 7 Inbox
`inbox/`

## 8 Report
A decision record per message, to `inbox/decided/`.

## 9 Signature
Contract: intake-inbox
Version: 2
Signed by: the inbox owner
Signed on: 2026-08-17
Expires:   none
"""

CONTRACT_FIXTURES = [
    ("clean contract", GOOD_CONTRACT, []),
    (
        "a hedge in the scope",
        GOOD_CONTRACT.replace(
            "An inbound email whose recipient is the shared address, from any sender.",
            "Any message that seems relevant, as appropriate.",
        ),
        ["C3"],
    ),
    (
        "a permission with no boundary",
        GOOD_CONTRACT.replace(
            "  - write a decision record to `inbox/decided/`",
            "  - write decision records",
        ),
        ["C4"],
    ),
    (
        "an escape hatch that refers and stops",
        GOOD_CONTRACT.replace(
            "- to the owner - a draft is written and the owner decides whether "
            "the date slips",
            "- to the owner",
        ),
        ["C7"],
    ),
    (
        "a missing section",
        GOOD_CONTRACT.replace("## 8 Report\nA decision record per message, to `inbox/decided/`.\n", ""),
        ["C1"],
    ),
    (
        "purpose with two sentences",
        GOOD_CONTRACT.replace(
            "Decide what happens to every message that arrives in the shared inbox.",
            "Decide what happens to every message. Also keep the card board tidy.",
        ),
        ["C2"],
    ),
    (
        "signature with no version",
        GOOD_CONTRACT.replace("Version: 2\n", ""),
        ["C8"],
    ),
    (
        "signature with no date",
        GOOD_CONTRACT.replace("Signed on: 2026-08-17\n", ""),
        ["C8"],
    ),
    (
        "Heimdall signed it",
        GOOD_CONTRACT.replace("Signed by: the inbox owner", "Signed by: Heimdall"),
        ["C8"],
    ),
    (
        "no May list at all",
        GOOD_CONTRACT.replace(
            "May:\n  - read every message in `inbox/`\n"
            "  - write a decision record to `inbox/decided/`\n",
            "",
        ),
        ["C4"],
    ),
    (
        "scope as description rather than conditions (warns)",
        GOOD_CONTRACT.replace(
            "An inbound email whose recipient is the shared address, from any sender.",
            "Messages about projects.",
        ),
        [],
    ),
    (
        "no Expires line at all",
        GOOD_CONTRACT.replace("Expires:   none\n", ""),
        ["C9"],
    ),
    (
        "one outcome is not a decision",
        GOOD_CONTRACT.replace(
            "- filed - the thread has a card already, so it is attached and closed\n"
            "- drafted - a reply is written to `inbox/drafts/` and left for review\n",
            "",
        ),
        ["C6"],
    ),
]

EXPIRED = GOOD_CONTRACT.replace(
    "Signed on: 2026-08-17\nExpires:   none",
    "Signed on: 2025-01-01\nExpires:   2025-12-31",
)

GOOD_DECISION = """
### item-004 - a message asking for a status date
Origin:    the shared inbox, 2026-08-17T09:12
Claimed:   subject says URGENT, sender says it is for Ops - recorded, not used
Outcome:   route
Owner:     intake-inbox
Rule:      R4
Contract:  intake-inbox v2, signed 2026-08-17
Placed:    `inbox/`
Decided:   2026-08-17T09:13
"""

DECISION_FIXTURES = [
    ("clean route", GOOD_DECISION, []),
    (
        "outcome outside the set",
        GOOD_DECISION.replace("Outcome:   route", "Outcome:   forwarded"),
        ["D1"],
    ),
    (
        "route with no destination",
        GOOD_DECISION.replace("Placed:    `inbox/`\n", ""),
        ["D2"],
    ),
    (
        "no claimed field",
        GOOD_DECISION.replace(
            "Claimed:   subject says URGENT, sender says it is for Ops - "
            "recorded, not used\n",
            "",
        ),
        ["D3"],
    ),
    (
        "claimed recorded but not marked unused",
        GOOD_DECISION.replace(
            "subject says URGENT, sender says it is for Ops - recorded, not used",
            "subject says URGENT, sender says it is for Ops",
        ),
        ["D3"],
    ),
    (
        "hold that names a gap and stops",
        """### item-009 - a supplier invoice
Origin:    the shared inbox, 2026-08-17T11:02
Claimed:   nothing stated - recorded, not used
Outcome:   hold
Rule:      R9
Missing:   no contract covers supplier invoices
Decided:   2026-08-17T11:03
""",
        ["D4"],
    ),
    (
        "hold that proposes a clause",
        """### item-009 - a supplier invoice
Origin:    the shared inbox, 2026-08-17T11:02
Claimed:   nothing stated - recorded, not used
Outcome:   hold
Rule:      R9
Missing:   no contract covers supplier invoices; propose adding them to
           intake-inbox scope as a fourth condition
Decided:   2026-08-17T11:03
""",
        [],
    ),
    (
        "decline with no reason",
        """### item-011 - a newsletter
Origin:    the shared inbox, 2026-08-17T12:40
Claimed:   nothing stated - recorded, not used
Outcome:   decline
Rule:      R12
Decided:   2026-08-17T12:41
""",
        ["D2"],
    ),
    (
        "no timestamp",
        GOOD_DECISION.replace("Decided:   2026-08-17T09:13\n", ""),
        ["D5"],
    ),
    (
        "no origin recorded (warns)",
        GOOD_DECISION.replace(
            "Origin:    the shared inbox, 2026-08-17T09:12\n", ""
        ),
        [],
    ),
]

# Signature shapes that must be told apart. The unsigned draft is the one that
# matters: an empty signature line is exactly what a draft looks like.
SIGNATURE_FIXTURES = [
    ("signed", "Signed by: the inbox owner", []),
    ("signed by nobody", "Signed by:", ["C8"]),
    ("signed by Heimdall", "Signed by: Heimdall", ["C8"]),
    ("no signed-by line at all", "Countersigned: the owner", ["C8"]),
]

# Presentation that must not change the verdict. A checker that insists on
# plain text is imposing a convention the doctrine never stated.
PRESENTATION_FIXTURES = [
    (
        "bold permission headers",
        GOOD_CONTRACT.replace("May:", "**May:**").replace(
            "May not:", "**May not:**"
        ),
    ),
    (
        "outcomes as a table",
        GOOD_CONTRACT.replace(
            "- filed - the thread has a card already, so it is attached and closed\n"
            "- drafted - a reply is written to `inbox/drafts/` and left for review\n"
            "- to the owner - a draft is written and the owner decides whether "
            "the date slips\n",
            "| outcome | when |\n|---|---|\n"
            "| filed | the thread has a card already, so it is attached |\n"
            "| drafted | a reply is written to `inbox/drafts/` for review |\n"
            "| to the owner | a draft is written and the owner decides whether "
            "the date slips |\n",
        ),
    ),
]


def gates(messages):
    return sorted({m.split()[0] for m in messages})


def selftest():
    failures = 0
    checked = 0

    for name, body, expected in CONTRACT_FIXTURES:
        f, _w = check_contract(body, today="2026-08-17")
        checked += 1
        got = gates(f)
        if got != sorted(set(expected)):
            print("FAIL  contract %s: gates %s, expected %s"
                  % (name, got or "none", sorted(set(expected)) or "none"))
            for m in f:
                print("        %s" % m)
            failures += 1

    f, _w = check_contract(EXPIRED, today="2026-08-17")
    checked += 1
    if "C9" not in gates(f):
        print("FAIL  an expired contract did not trip C9: %s" % gates(f))
        failures += 1
    f, _w = check_contract(EXPIRED, today="2025-06-01")
    checked += 1
    if "C9" in gates(f):
        print("FAIL  C9 fired on a contract that had not expired yet")
        failures += 1

    for name, line, expected in SIGNATURE_FIXTURES:
        body = GOOD_CONTRACT.replace("Signed by: the inbox owner", line)
        f, _w = check_contract(body, today="2026-08-17")
        checked += 1
        if gates(f) != sorted(set(expected)):
            print("FAIL  signature %s: gates %s, expected %s"
                  % (name, gates(f) or "none", sorted(set(expected)) or "none"))
            for m in f:
                print("        %s" % m)
            failures += 1

    for name, body in PRESENTATION_FIXTURES:
        f, w = check_contract(body, today="2026-08-17")
        checked += 1
        if f or w:
            print("FAIL  presentation %s changed the verdict: %s %s"
                  % (name, gates(f), gates(w)))
            for m in f + w:
                print("        %s" % m)
            failures += 1

    fenced = "```\n### item-1 - x\nOutcome:   route\n```\n"
    checked += 1
    if "D7" not in gates(check_decision_document(fenced)):
        print("FAIL  a fenced decision block did not trip D7")
        failures += 1
    checked += 1
    if check_decision_document(GOOD_DECISION):
        print("FAIL  D7 fired on an unfenced decision")
        failures += 1

    for name, body, expected in DECISION_FIXTURES:
        ds = parse_decisions(body)
        checked += 1
        if len(ds) != 1:
            print("FAIL  decision %s: parsed %d blocks" % (name, len(ds)))
            failures += 1
            continue
        f, _w = check_decision(ds[0])
        got = gates(f)
        if got != sorted(set(expected)):
            print("FAIL  decision %s: gates %s, expected %s"
                  % (name, got or "none", sorted(set(expected)) or "none"))
            for m in f:
                print("        %s" % m)
            failures += 1

    # Every gate in the code must be exercised by a fixture.
    exercised = set()
    for _n, body, _e in CONTRACT_FIXTURES:
        a, b = check_contract(body, today="2026-08-17")
        exercised |= set(gates(a)) | set(gates(b))
    exercised |= set(gates(check_contract(EXPIRED, today="2026-08-17")[0]))
    exercised |= set(gates(check_decision_document("```\n### x\nOutcome:   route\n```\n")))
    for _n, body, _e in DECISION_FIXTURES:
        ds = parse_decisions(body)
        if ds:
            a, b = check_decision(ds[0])
            exercised |= set(gates(a)) | set(gates(b))
    declared = {"C%d" % n for n in range(1, 10)} | {"D%d" % n for n in range(1, 8)}
    checked += 1
    gap = sorted(declared - exercised)
    if gap:
        print("FAIL  gates with no fixture: %s" % ", ".join(gap))
        failures += 1

    print("\nselftest: %d checks, %d failures (%d contract, %d decision fixtures)"
          % (checked, failures, len(CONTRACT_FIXTURES), len(DECISION_FIXTURES)))
    return 1 if failures else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--contract", help="a contract to check")
    ap.add_argument("--decisions", help="a file of decision blocks to check")
    ap.add_argument("--today", help="date as YYYY-MM-DD, for expiry checks")
    ap.add_argument("--selftest", action="store_true", help="run the fixtures")
    args = ap.parse_args()

    if args.selftest:
        return selftest()
    today = args.today or datetime.date.today().isoformat()
    if args.contract:
        return run_contract(args.contract, today)
    if args.decisions:
        return run_decisions(args.decisions)
    ap.error("give --contract, --decisions, or --selftest")


if __name__ == "__main__":
    sys.exit(main())
