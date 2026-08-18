# Output style — the HTML deliverable

> **Canonical source.** This file's HTML/CSS template is not authored here - it is one of six
> hand-copied instances of the Taurus house style (Heimdall, Cassini, Mimir, Forseti, Kvasir, Vör
> each carry their own, tokens filled in for that role). The source lives outside all six repos, in
> the workspace that built this pass (`taurus-house-style/template.html` and `spec.md`, dated
> 2026-08-18). There is no shared distribution mechanism yet - per `forseti/DEFECTS.md` D3, that is
> a deliberate, open deferral, not an oversight.
>
> **Version: 2026-08-18-v1.** If you change the palette, type, or layout here, the same change is
> needed by hand in the other five roles' `reference/output-style.md` until that mechanism exists -
> bump this line in every copy you touch, so drift is visible rather than silent.

`rules.md`'s *The HTML deliverable* section requires every run to render its own decision blocks into
this template and write the result as an actual `.html` file, not paste it as markdown or show it as a
code block in the chat. This file is that template, with Heimdall's own fixed values already filled
in, plus the mapping from Heimdall's decision blocks onto its parts.

## The tokens

Three of the template's tokens are fixed for Heimdall and are already substituted in the copy below —
do not re-derive them at run time:

| token | Heimdall's fixed value |
|---|---|
| `{{NAME}}` | `HEIMDALL` (masthead only; the rest of the folder's prose still says "Heimdall") |
| `{{ROLE_NOUN}}` | `operator` — renders as "the operator" under the masthead |
| `{{FIELD_CAPTION}}` | `OPERATIONS` — the footer's right-hand caption |

Four tokens stay open and are filled once per run, from that run's own material:

| token | filled from |
|---|---|
| `{{DATE}}` | the date the run decided this batch — the same date on the `Decided:` line of the blocks below it |
| `{{SUBJECT_OR_SESSION_ID}}` | the run's own identifier — e.g. `run 2026-08-17-01`, matching the `reports/run-<date>-<nn>.html` filename this file is written to |
| `{{DOCUMENT_TITLE}}` | a one-line title for the run, e.g. "Routing decisions — 2026-08-17" |
| the `<h1>` and `.lede` text | see below |

## Mapping Heimdall's own sections onto the template

Heimdall's deliverable is a run's decision blocks (`rules.md`, *The decision block*), not a narrative
report — the mapping stays literal on purpose, so the HTML is a rendering of what the ledger already
holds and not a second, looser account of it.

- **`.lede`** — one or two plain sentences giving the run's shape: how many items arrived and the
  outcome mix. *"9 items arrived; 5 routed, 1 split into 2, 1 duplicate, 1 held, 1 declined."*
- **One `<h2>` per decision block**, titled with that block's own heading verbatim — `<item id> - <one
  line, what arrived>` — in the order the items were decided. Do not summarise or retitle it.
- **One `.callout` per decision**, labelled `the rule that decided`, carrying the outcome and the rule
  id that produced it — *"route — R4a"*, *"hold — R8"*, *"duplicate — R1"*. This is the one fact a
  reader should never have to hunt for.
- **A `table` per decision** for the block's remaining fields — `Origin`, `Claimed`, `Owner`,
  `Contract`, `Placed`, `Linked`, `Missing`, `Reason`, `Excluded`, `Decided` — one row per field that is
  present on that block, in the field order `rules.md` gives them. Fields the block deleted (because
  its outcome does not carry them) do not get a row; an absent field is not rendered as blank.
- **Body `<p>` text**, where the decision block carries prose beyond its fields (the reasoning under a
  `hold`'s `Missing:` line, a `split`'s three-condition check) — quoted as it was written, not
  paraphrased.
- **`<hr class="divider">`** between one item's section and the next.
- **Excluded operators** named at phase 2 for this run, if any, get their own short `<h2>` near the top
  ("Excluded at authority") ahead of the per-item sections, listing each name and the vault check that
  excluded it — this is `Excluded:` carried forward the same way it is carried into the ledger.

Never render an embedded operator's own outcome (`log`, `card`, `refer`, and the rest) anywhere in this
file. The boundary in `routing.md` §4 applies to the HTML exactly as it applies to the reply: Heimdall
reads that a matching outcome exists at R4c and never further than that.

## The template

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>HEIMDALL — {{DOCUMENT_TITLE}}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=EB+Garamond:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
<style>
  :root{
    --paper:        #f3ead6;
    --paper-edge:   #e6d8b4;
    --ink:          #2b2013;
    --ink-soft:     #5b4c34;
    --wood-dark:    #201609;
    --wood-mid:     #34240f;
    --brass:        #b6893f;
    --brass-bright: #d9b06b;
    --rule:         rgba(43,32,19,0.28);
    --shadow:       rgba(0,0,0,0.35);
  }
  @media (prefers-color-scheme: dark){
    :root{
      --paper:      #241a10;
      --paper-edge: #1a1109;
      --ink:        #ecdfc0;
      --ink-soft:   #b8a37d;
      --wood-dark:  #120c05;
      --wood-mid:   #1c130a;
      --brass:      #c99b4c;
      --brass-bright:#e6bd76;
      --rule:       rgba(236,223,192,0.22);
      --shadow:     rgba(0,0,0,0.6);
    }
  }

  *{ box-sizing:border-box; }
  html,body{ margin:0; padding:0; }
  body{
    background: var(--wood-dark);
    background-image:
      radial-gradient(ellipse at 20% -10%, rgba(217,176,106,0.10), transparent 55%),
      linear-gradient(180deg, var(--wood-dark), var(--wood-mid));
    color: var(--ink);
    font-family: 'EB Garamond', Georgia, 'Times New Roman', serif;
    font-size: 18px;
    line-height: 1.6;
  }

  /* ---------- masthead ---------- */
  .masthead{
    padding: 3.2rem 2rem 2.2rem;
    text-align: left;
    max-width: 860px;
    margin: 0 auto;
  }
  .masthead .name{
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-weight: 600;
    font-size: clamp(2.4rem, 6vw, 3.6rem);
    letter-spacing: 0.18em;
    color: var(--brass-bright);
    text-shadow: 0 1px 0 rgba(0,0,0,0.4), 0 0 24px rgba(217,176,106,0.15);
    margin: 0;
    text-transform: uppercase;
  }
  .masthead .rule{
    height: 1px;
    background: linear-gradient(90deg, var(--brass) 0%, rgba(182,137,63,0.15) 70%, transparent 100%);
    margin: 0.55em 0 0.7em;
  }
  .masthead .role{
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-style: italic;
    font-weight: 500;
    font-size: 1.15rem;
    color: #cabb98;
    margin: 0 0 0.3em;
  }
  .masthead .meta{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 0.78rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #8a7a5c;
  }

  /* ---------- page / content card ---------- */
  .page{
    max-width: 860px;
    margin: 0 auto 3rem;
    background: var(--paper);
    border: 1px solid var(--paper-edge);
    box-shadow: 0 20px 50px var(--shadow);
    border-radius: 2px;
    padding: 3rem 3.2rem 3.4rem;
  }
  @media (max-width: 640px){
    .page{ padding: 2rem 1.3rem 2.4rem; margin-left:0.6rem; margin-right:0.6rem; }
    .masthead{ padding: 2.2rem 1.3rem 1.6rem; }
  }

  .page h1, .page h2, .page h3{
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-weight: 600;
    color: var(--ink);
  }
  .page h1{
    font-size: 1.9rem;
    letter-spacing: 0.02em;
    margin: 0 0 0.3em;
  }
  .page h2{
    font-size: 1.35rem;
    text-transform: uppercase;
    letter-spacing: 0.10em;
    color: var(--ink-soft);
    border-bottom: 1px solid var(--rule);
    padding-bottom: 0.35em;
    margin: 2.2em 0 0.9em;
  }
  .page h2:first-of-type{ margin-top: 0.4em; }
  .page h3{
    font-size: 1.1rem;
    font-style: italic;
    color: var(--ink);
    margin: 1.6em 0 0.5em;
  }
  .page p{ margin: 0 0 1em; }
  .page ul, .page ol{ margin: 0 0 1.1em; padding-left: 1.3em; }
  .page li{ margin: 0.3em 0; }

  .page .lede{
    font-size: 1.08rem;
    color: var(--ink-soft);
    font-style: italic;
    border-left: 2px solid var(--brass);
    padding-left: 0.9em;
    margin: 0 0 1.8em;
  }

  .callout{
    border-left: 2px solid var(--brass);
    background: rgba(182,137,63,0.08);
    padding: 0.85em 1.1em;
    margin: 1.2em 0;
    font-size: 0.98rem;
  }
  .callout .label{
    display:block;
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-style: italic;
    color: var(--brass);
    margin-bottom: 0.25em;
  }

  table{ width:100%; border-collapse: collapse; margin: 1.2em 0; font-size: 0.95rem; }
  th, td{ text-align:left; padding: 0.5em 0.7em; border-bottom: 1px solid var(--rule); }
  th{ font-family:'Cormorant Garamond', Georgia, serif; text-transform:uppercase; letter-spacing:0.06em; font-size:0.82rem; color: var(--ink-soft); }

  .divider{
    border: none;
    border-top: 1px solid var(--rule);
    margin: 2em 0;
  }

  .quote-source{
    display:block;
    font-size: 0.85rem;
    color: var(--ink-soft);
    margin-top: 0.4em;
  }

  footer{
    max-width: 860px;
    margin: 0 auto 3rem;
    padding: 0 3.2rem;
    display:flex;
    justify-content:space-between;
    align-items:center;
    font-size: 0.72rem;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: #8a7a5c;
  }
  footer .rule{ flex:1; height:1px; background:var(--rule); margin: 0 1em; }
</style>
</head>
<body>

  <div class="masthead">
    <div class="name">HEIMDALL</div>
    <div class="rule"></div>
    <div class="role">the operator</div>
    <div class="meta">{{DATE}} &middot; {{SUBJECT_OR_SESSION_ID}}</div>
  </div>

  <div class="page">

    <h1>{{DOCUMENT_TITLE}}</h1>
    <p class="lede">{{One or two sentence summary — how many items arrived and the outcome mix.}}</p>

    <h2>{{<item id> - <one line, what arrived>, verbatim from the decision block}}</h2>

    <div class="callout">
      <span class="label">the rule that decided</span>
      {{outcome — rule id, e.g. "route — R4a"}}
    </div>

    <table>
      <tr><th>field</th><th>value</th></tr>
      <tr><td>{{field name, e.g. Origin}}</td><td>{{field value}}</td></tr>
    </table>

    <p>{{Any prose the decision block carries beyond its fields — reasoning under Missing, the split
    conditions — quoted, not paraphrased.}}</p>

    <hr class="divider">

    <h2>{{Next decision block's own heading}}</h2>
    <p>{{...}}</p>

  </div>

  <footer>
    <span>TAURUS</span>
    <span class="rule"></span>
    <span>OPERATIONS</span>
  </footer>

</body>
</html>
```
