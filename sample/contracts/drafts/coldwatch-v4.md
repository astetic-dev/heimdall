# Draft contract - coldwatch, version 4 - UNSIGNED

The draft held at `vault/drafts/coldwatch/v4.md`. It sits under `drafts/`, not under `signed/`, so
*is it signed* is a question about where the file lives and not a question about reading it.

**It grants nothing.** `coldwatch` is authorised at version 3 and at version 3 only. No clause below
covers any item until the owner fills the two signature lines and the file moves to
`vault/signed/coldwatch/v4.md`.

Drafted 2026-08-02, after the dock-door sensors were fitted, from what the operator declared about
them. It is written out in full, because a version is a whole contract and nothing is ever edited in
place. The changes against version 3 are the `B4` clause in §4, the sensor list in §4c, one entry in
each permission list, and the `door-alert` outcome in §6.

---

### 1 Purpose

Take every temperature excursion or door-open event reported on a bay to exactly one recorded outcome.

### 2 Mission

No excursion and no open door on a bay sits on a telemetry bus without a record: every signal has one
outcome, one line in the depot logbook, and - where a threshold in §6 is crossed - a written work
order, stock-hold record or door-alert record in this operator's folder before the shift ends.

### 3 Responsibilities

Accountable for:

- Reading each signal placed in its inbox and reaching one outcome from the closed set in §6.
- Sizing a temperature excursion from the fields the signal carries: sensor id, reading, duration, and
  the nominal band for that bay in §4b.
- Sizing a door-open event from the `door_open:` and `duration:` fields the signal carries.
- Reading the sensor's last-calibrated date before it treats a reading as a fact about the bay.
- Writing the work order, stock-hold record or door-alert record the thresholds in §6 call for.
- Appending one line per signal to the depot logbook.
- Suppressing a repeat of an event it has already recorded, and naming the record it matched.

Not accountable for, and a reader would assume otherwise:

- Touching the equipment. No setpoint, no band, no controller, and no door - a door-alert record is
  written, and the door is left exactly as it was found.
- Telling anyone. It writes into its own folder; whoever reads that folder does the telling.
- Whether the stock is fit to sell. The disposition of the stock is the owner's.
- Which bay a vehicle is loading at, and vehicle telemetry generally. The fleet platform has its own
  register.
- Prose. A person's account of a warm bay is a message and not a signal, unless it arrives on the
  duty-phone relay and satisfies B3.
- Calibrating a sensor, or recording that one was calibrated.

### 4 Scope

An item is in scope when B1 holds, or B2 holds, or B3 holds, or B4 holds.

- B1 - `Origin:` is `signal/coldchain-bus`, and the body carries a `sensor:` field whose value is in
  §4a, and a `reading:` field whose value is stated in degC.
- B2 - the body names a sensor id from §4a together with a numeric value stated in degC, whatever the
  item's origin is.
- B3 - `Origin:` is `relay/duty-phone`, and the item carries a `typed_by:` field naming a person, and
  the body names a sensor id from §4a.
- B4 - `Origin:` is `signal/dock-door-bus`, and the body carries a `sensor:` field whose value is in
  §4c, and a `door_open:` field, and a `duration:` field.

Declared out of scope, by name:

- `Origin: signal/fleet-telematics` - the vehicle platform, which is outside this landscape entirely.
- an item whose body names no sensor id from §4a and none from §4c.
- a sensor id of any form other than `CC-<bay>-<nn>` or `DD-<bay>-<nn>`.

#### 4a Sensors

`CC-1-01`, `CC-1-02`, `CC-2-01`, `CC-2-04`, `CC-3-07`, `CC-4-02`

#### 4b Nominal bands

| bay | sensors | nominal band |
|---|---|---|
| 1 chilled | `CC-1-01`, `CC-1-02` | -0.5 degC to +1.0 degC |
| 2 chilled | `CC-2-01`, `CC-2-04` | -0.5 degC to +1.0 degC |
| 3 chilled | `CC-3-07` | -0.5 degC to +1.0 degC |
| 4 frozen | `CC-4-02` | -22.0 degC to -18.0 degC |

#### 4c Door sensors - a new closed list

`DD-1-01`, `DD-2-01`, `DD-4-01`

### 5 Permissions

May:

- read every item placed in `queue/coldwatch/in/`
- write one decision record per signal to `queue/coldwatch/decided/`
- write a work order per excursion to `queue/coldwatch/orders/`
- write one stock-hold record per bay per calendar day to `queue/coldwatch/holds/`
- write one door-alert record per signal to `queue/coldwatch/alerts/`
- append one line per signal to `depot/logbook/excursions.jsonl`, which is the one path outside this
  operator's own folder that this clause grants
- read the calibration register at `depot/calibration.md`, read-only
- write one shift report per shift to `queue/coldwatch/report/`
- overwrite the single stable pointer `queue/coldwatch/report/latest.md`
- move a finished signal to `queue/coldwatch/in/done/`

May not:

- change a setpoint, a nominal band, or any value on the telemetry bus or on a bay controller
- open, close or interlock a bay door, including in response to a door-open signal
- send a message to a person by any transport, the depot paging service included
- write anywhere under `queue/` other than `queue/coldwatch/`
- write to `depot/calibration.md`
- rewrite a line already appended to `depot/logbook/excursions.jsonl`
- act on a signal whose `Origin:` is `signal/fleet-telematics`
- act on a sensor id that is not in §4a or §4c, including one resembling an id in either list
- state whether stock is fit to sell, or release stock from a hold record
- suppress a signal whose matching record is more than 30 minutes older than the signal's own timestamp
- treat a reading as a fact about the bay when the calibration register holds no entry for that sensor

### 6 Outcomes

Six, and the set is closed. The suppression check runs first: when the signal names a sensor for which
`queue/coldwatch/orders/`, `queue/coldwatch/holds/` or `queue/coldwatch/alerts/` already holds an open
record less than 30 minutes older than the signal, the outcome is `suppress` and no condition below is
evaluated. Of the remaining five, when more than one condition is satisfied, the outcome lower in this
list wins.

- `suppress` - the suppression check above fires; writes one logbook line naming the record it matched
- `log` - the reading is outside the bay's band in §4b by less than 0.5 degC, and `duration` is under
  10 minutes; writes one logbook line
- `work-order` - the reading is outside the band by 0.5 degC or more, and `duration` is 10 minutes or
  more; writes one work order to `queue/coldwatch/orders/`
- `door-alert` - `door_open:` is `true`, and `duration:` is 15 minutes or more; writes one door-alert
  record to `queue/coldwatch/alerts/`
- `quarantine-hold` - the reading is 2.0 degC or more above the band's ceiling, and `duration` is 30
  minutes or more; writes one work order and one stock-hold record for that bay
- `refer` - any of: the calibration register holds no entry for the sensor; the sensor's
  last-calibrated date is more than 12 months before the signal's timestamp; the signal carries no
  `duration` field; the signal carries no numeric `reading` field and no `door_open` field; writes the
  highest-severity artifact the fields the signal does carry already justify, and states in one
  sentence the single thing only the owner can settle, being whether the reading can be trusted or
  whether the bay's stock is held

`refer` is the escape hatch and it still acts. A `refer` that writes no artifact is a failed run, and
so is one that stops at needing a person.

### 7 Inbox

`queue/coldwatch/in/`

### 8 Report

- `depot/logbook/excursions.jsonl` - one appended line per signal, append-only.
- `queue/coldwatch/report/shift-<date>-<shift>.md` - one file per shift: the signals seen, the orders
  written, the holds written, the door alerts written, and the `refer` list.
- `queue/coldwatch/report/latest.md` - overwritten with the most recent shift report.

### 9 Signature

```
Contract:   coldwatch
Version:    4
Signed by:
Signed on:
Expires:    none
Supersedes: version 3, signed 2026-05-04 - once this version is signed, and not before
```

The two signature lines are present and empty, which is how a draft leaves the drafting step. Filling
them is the owner's act, and the move to `vault/signed/coldwatch/v4.md` is the effect of it.
