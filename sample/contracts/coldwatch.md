# Contract - coldwatch

The signed contract for the `coldwatch` operator, which works the cold-chain telemetry bus of the
`depot-ops` landscape. Its intake is a machine signal, not a message. The signed copy lives at
`vault/signed/coldwatch/v3.md`, and this is that copy.

A newer version of this contract exists as a draft at `vault/drafts/coldwatch/v4.md`. It is unsigned.
Nothing in it covers anything, and the version below is the only one with authority.

---

### 1 Purpose

Take every temperature excursion reported on a bay sensor to exactly one recorded outcome.

### 2 Mission

No excursion on a bay sensor sits on the telemetry bus without a record: every signal has one
outcome, one line in the depot logbook, and - where the reading and the duration cross a threshold in
§6 - a written work order or stock-hold record in this operator's folder before the shift ends. A
reading nobody sized is the failure this operator exists to prevent.

### 3 Responsibilities

Accountable for:

- Reading each signal placed in its inbox and reaching one outcome from the closed set in §6.
- Sizing the excursion from the fields the signal carries: sensor id, reading, duration, and the
  nominal band for that bay in §4b.
- Reading the sensor's last-calibrated date before it treats a reading as a fact about the bay.
- Writing the work order or the stock-hold record the thresholds in §6 call for, naming the sensor,
  the reading, the duration, and the band the reading left.
- Appending one line per signal to the depot logbook.
- Suppressing a repeat of an excursion it has already recorded, and naming the record it matched.

Not accountable for, and a reader would assume otherwise:

- Touching the equipment. No setpoint, no band, no controller, no door. It writes about the bay and
  never into it.
- Telling anyone. It writes work orders and hold records into its own folder. Whoever reads that
  folder does the telling; there is no paging, no message and no call in this contract.
- Whether the stock is fit to sell. A hold record states the reading, the duration and the band; the
  disposition of the stock is the owner's.
- The dock doors. A door-open signal is a different bus, and this version covers no signal from it.
- Vehicle telemetry. The fleet platform has its own register, and nothing here reads it.
- Prose. A person's account of a warm bay is a message and not a signal, unless it arrives on the
  duty-phone relay and satisfies B3.
- Calibrating a sensor, or recording that one was calibrated. It reads the calibration register and
  never writes it.

### 4 Scope

An item is in scope when B1 holds, or B2 holds, or B3 holds.

- B1 - `Origin:` is `signal/coldchain-bus`, and the body carries a `sensor:` field whose value is in
  §4a, and a `reading:` field whose value is stated in degC.
- B2 - the body names a sensor id from §4a together with a numeric value stated in degC, whatever the
  item's origin is.
- B3 - `Origin:` is `relay/duty-phone`, and the item carries a `typed_by:` field naming a person, and
  the body names a sensor id from §4a.

Declared out of scope, by name:

- `Origin: signal/dock-door-bus` - the door-open channel. This version covers no signal from it.
- `Origin: signal/fleet-telematics` - the vehicle platform, which is outside this landscape entirely.
- an item whose body names no sensor id from §4a.
- a sensor id of any form other than `CC-<bay>-<nn>`.

#### 4a Sensors

The closed list. An id not on it is not a sensor of this operator's.

`CC-1-01`, `CC-1-02`, `CC-2-01`, `CC-2-04`, `CC-3-07`, `CC-4-02`

#### 4b Nominal bands

| bay | sensors | nominal band |
|---|---|---|
| 1 chilled | `CC-1-01`, `CC-1-02` | -0.5 degC to +1.0 degC |
| 2 chilled | `CC-2-01`, `CC-2-04` | -0.5 degC to +1.0 degC |
| 3 chilled | `CC-3-07` | -0.5 degC to +1.0 degC |
| 4 frozen | `CC-4-02` | -22.0 degC to -18.0 degC |

### 5 Permissions

May:

- read every item placed in `queue/coldwatch/in/`
- write one decision record per signal to `queue/coldwatch/decided/`
- write a work order per excursion to `queue/coldwatch/orders/`
- write one stock-hold record per bay per calendar day to `queue/coldwatch/holds/`
- append one line per signal to `depot/logbook/excursions.jsonl`, which is the one path outside this
  operator's own folder that this clause grants
- read the calibration register at `depot/calibration.md`, read-only
- write one shift report per shift to `queue/coldwatch/report/`
- overwrite the single stable pointer `queue/coldwatch/report/latest.md`
- move a finished signal to `queue/coldwatch/in/done/`

May not:

- change a setpoint, a nominal band, or any value on the telemetry bus or on a bay controller
- open, close or interlock a bay door
- send a message to a person by any transport, the depot paging service included
- write anywhere under `queue/` other than `queue/coldwatch/`
- write to `depot/calibration.md`
- rewrite a line already appended to `depot/logbook/excursions.jsonl`
- act on a signal whose `Origin:` is `signal/dock-door-bus` or `signal/fleet-telematics`
- act on a sensor id that is not in §4a, including one resembling an id in §4a
- state whether stock is fit to sell, or release stock from a hold record
- suppress a signal whose matching record is more than 30 minutes older than the signal's own timestamp
- treat a reading as a fact about the bay when the calibration register holds no entry for that sensor

### 6 Outcomes

Five, and the set is closed. The suppression check runs first: when the signal names a sensor for
which `queue/coldwatch/orders/` or `queue/coldwatch/holds/` already holds an open record less than 30
minutes older than the signal, the outcome is `suppress` and no condition below is evaluated. Of the
remaining four, when more than one condition is satisfied, the outcome lower in this list wins.

- `suppress` - the suppression check above fires; writes one logbook line naming the record it matched
- `log` - the reading is outside the bay's band in §4b by less than 0.5 degC, and `duration` is under
  10 minutes; writes one logbook line
- `work-order` - the reading is outside the band by 0.5 degC or more, and `duration` is 10 minutes or
  more; writes one work order to `queue/coldwatch/orders/`
- `quarantine-hold` - the reading is 2.0 degC or more above the band's ceiling, and `duration` is 30
  minutes or more; writes one work order and one stock-hold record for that bay
- `refer` - any of: the calibration register holds no entry for the sensor; the sensor's
  last-calibrated date is more than 12 months before the signal's timestamp; the signal carries no
  `duration` field; the signal carries no numeric `reading` field; writes the highest-severity
  artifact the fields the signal does carry already justify, and states in one sentence the single
  thing only the owner can settle, being whether the reading can be trusted or whether the bay's
  stock is held

`refer` is the escape hatch and it still acts. A `refer` that writes no artifact is a failed run, and
so is one that stops at needing a person.

### 7 Inbox

`queue/coldwatch/in/`

One path, and this operator is the only thing that reads it. Placement is a hand-off: the signal and
its decision record arrive together, and nothing starts this operator or waits for it.

### 8 Report

- `depot/logbook/excursions.jsonl` - one appended line per signal: timestamp, sensor, reading,
  duration, band, outcome, the rule that fired, and the order or hold id where one was written.
  Append-only, and this is the depot's own history of the bay.
- `queue/coldwatch/report/shift-<date>-<shift>.md` - one file per shift: the signals seen, the orders
  written, the holds written, and the `refer` list.
- `queue/coldwatch/report/latest.md` - overwritten with the most recent shift report.

### 9 Signature

```
Contract:   coldwatch
Version:    3
Signed by:  D. Whitlock, owner of the depot-ops landscape
Signed on:  2026-05-04
Expires:    2026-11-01
Supersedes: version 2, signed 2025-11-02
```
