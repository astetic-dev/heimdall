# Input voor de operator-build — comp 7, "The Operator"

Aangeleverd door Arjen op 2026-08-17. Dit is **bronmateriaal**, geen doctrine: de brief en de
uitslag staan hieronder letterlijk, en wat ervan is nagetrokken staat er strikt van gescheiden in
deel 3. De rol zelf wordt vastgelegd in `..\ICM-ROLLEN.md`, sectie *De operator*.

De ronde liep in juni 2026 (Nightwatch' commits dragen *"Built for Weekly Competition #7 (The
Operator)"*, 2026-06-08). Porter was Arjens inzending en kreeg een standout-vermelding.

---

## Deel 1 — De brief, letterlijk

> 🔥 THE ANGLE THIS WEEK
>
> An operator is NOT a chatbot.
>
> A chatbot responds. An operator makes a decision, then routes the work.
>
> When the operator gets an input, it shouldn't ask the user what to do. It should decide and act.
> The user comes back to find the work already done, or correctly flagged for their input.
>
> That distinction is the whole assignment this week. Your rules.md is where you encode the
> decision logic. "Use good judgment" is not a rule. "If years of experience is under 3, decline
> unless they've shipped a notable open source project" is.

Drie dingen die daarin staan en die makkelijk te missen zijn bij snel lezen:

1. **"decide and act"** — twee dingen, niet één. Beslissen én de uitvoering routeren.
2. **"or correctly flagged for their input"** — doorzetten naar de mens is een *toegestane* uitkomst,
   en het woord is **correctly**: het is een beslissing met een reden, niet een onthouding.
3. **`rules.md` is de plek.** De beslislogica hoort in de map, niet in het hoofd van de bouwer en
   niet in een systeemprompt.

## Deel 2 — De uitslag, letterlijk

### Winnaar — Nightwatch, Gabriel Azoulay

> On-call alert triage for a small team with no big tooling budget. Drop in an alert and it makes
> one call, page, ticket, suppress, or flag, and drafts the message for you.
>
> What put it over the top is that the judgment lives in the folder, not in Gabriel's head. It
> scores on real business impact instead of whatever the alert shouts loudest, so the one customer
> paying you eighty grand a year outranks a cosmetic warning every time. And before he shipped it,
> he tested it cold on a fresh model with three alerts it had never seen. It called all three the
> way he would have. That is the whole assignment, done clean.
>
> He also shipped a second one, Claimwise, a first-pass claims adjuster running the same discipline
> in a totally different domain. Range like that is useful in this day in age, and it stood out.

- https://github.com/NFTYoginis/nightwatch
- https://github.com/NFTYoginis/claimwise
- https://nftyoginis.github.io/nightwatch

### Die eruit sprongen

> **The Pipeline Operator — Jayden Forshee.** Runs a whole sales pipeline. Paste a lead and it
> grades it, writes the outreach, and moves the card itself. The live board where you watch cards
> move on their own, sat right next to a normal chatbot, was one of the clearest ways anyone has
> shown what an operator actually is.
> https://github.com/griffainai/studio-pipeline-operator — board: https://pipeline-operator.vercel.app/board
>
> **job-fit — Jodi Paige-Lee.** A job posting and your resume and it tells you whether to apply,
> where you would get screened out, and what to fix before you do. The neat part is the model never
> picks the number, the code does, so the same inputs always give the same answer. Comes with a
> 90-second check anyone can run themselves.
> https://github.com/jmarielee/job-fit — live: https://jmarielee.github.io/job-fit/
>
> **Subscription Auditor — Sunny Singh.** Paste your subscriptions and it tells you what to keep,
> downgrade, or cancel, with the reason it made each call and a savings total. Simple, useful, and
> you can point it at anyone's setup by editing one table.
> https://github.com/ms-codehorizon/subscription-auditor
>
> **Porter — Arjen Stet.** Reads a project manager's inbox and handles each email end to end. Files
> it, replies, makes the right card, or flags the few that are really yours. It learns from your
> corrections and hands you a tidy dashboard instead of a wall of unread mail.
> https://github.com/astetic-dev/porter-intake-operator — walkthrough: https://youtu.be/V3rkvH7QL6w

### Honourable mentions

> **ReviewedIt — Mark Gubuan.** Makes the call on manual journal entries for finance teams.
> Approve, revise, hold, or escalate, with the standard it is citing right there. Already running
> inside a real company. https://github.com/mgubuan/ReviewedIt
>
> **SentinelRx — Xavier Vincent.** Scan an over-the-counter medicine label and it tells a caregiver
> whether it is safe to give, safe with a timing gap, a hard no, or a call-the-pharmacist. Real
> safety data sitting behind every answer. https://github.com/Xavier-XVI/SentinelRx
>
> **Ledgerline — Carla Bosteder.** Handles replies to payment reminders. Works out who is paying,
> who is disputing, who needs a plan, and routes it without bugging the owner. First time entering,
> and she came in with a working app on top of it. https://github.com/smiln32/Ledgerline

### Overig uit de post

> That is four specialists now for your portfolio. Coach, Researcher, Operator, and this set, all
> sitting together as proof of range you can link from anywhere.
>
> New rhythm from here: competitions go bi-weekly. Same methodology, more time to build, more time
> to breathe.

---

## Deel 3 — Wat er van die claims is nagetrokken

**De uitslag-post is een secundaire bron.** De repo's zijn op 2026-08-17 gelezen. Wat volgt is wat
er in de machinerie staat, met bestandsverwijzing. Dit deel is niet van de organisator en moet niet
als brief worden gelezen.

### Bevestigd, en over te nemen

**De verwerping — de sterkste vondst van de ronde.** `nightwatch/rules.md` STEP 0 houdt de
prioriteit onafhankelijk van de input door diens eigen claim expliciet weg te gooien:

> *"Raw severity — what the tool claims. Recorded, then ignored for the decision."*

Beter dan een weging, om een toetsbare reden: **een verwerping kun je controleren, over een gewicht
kun je twisten.** Direct toepasbaar op Porter, waar mails met URGENT in de subject hetzelfde
probleem geven.

**De impact-as is geen score.** Geen gewichten, niets opgeteld: drie gesloten categorische assen
(blast radius, impact, trajectory) naar een cel in `reference/severity-matrix.md`, plus één
conflictregel (*"When two rows could apply, take the higher severity"*) en een fail-safe in de
matrix zelf (*"Cannot size impact → Treat as SEV2 and PAGE"*). Numerieke drempels bestaan alleen als
omzetters naar een as: *"≥5% sustained ≥5 min = Hard-down. 1–5% = Degraded."*

**De noodrem handelt alsnog.** `nightwatch/rules.md` STEP 8 eist drie condities samen (novel én
niet in te schatten én onbekend/verslechterend) en forceert dan nog steeds een actie:

> *"A FLAG is 'here's my best safe action AND the specific thing only you can decide' — never 'I
> don't know, you handle it.'"*

En bij SentinelRx hangt de noodrem aan een eigenschap van de **input**, niet aan een gevoel over de
zaak: *"Escalation is triggered by label complexity, not patient demographics."* Met daarnaast
*"One decision per interaction. Always. Never return open-ended responses or 'it depends.'"*

**De citatie hangt aan de regel-rij, niet aan het output-sjabloon.** In `ReviewedIt/rules.md` zijn
de zeven DO-NOT-POST-condities een tabel met een kolom `Standard`. De norm is dus al benoemd door de
regel die vuurde; het outputveld transcribeert hem alleen. **Dit is het over te nemen deel — niet het
sjabloon.**

**Een regel-id per beslissing.** `subscription-auditor/reference/report-schema.md` eist per item
`"rule": "4a+4d"`. Dat is ReviewedIts citatie naar binnen gericht, en het maakt een beslissing
herleidbaar tot de regel die hem nam.

**Het model levert labels, de code beslist.** Alleen `job-fit` heeft dit echt, en de grens ligt op
één plek: het model levert een compleet rapport inclusief zijn eigen cijfer, en `scoring.js:343-350`
gooit dat cijfer weg en rekent opnieuw met een pure functie over de **labels**
(`{tier, centrality, status, obtainable}`). Gevolg dat groter is dan determinisme: omdat elke regel
een predicaat over gelabelde velden moet zijn, heeft *"use good judgment"* in die vorm **geen
syntax**. Preventie door structuur.

**Een test die de rol test in plaats van de uitkomst.**
`studio-pipeline-operator/tests/test-prompts.md`, vijftien prompts met vooraf vastgelegde verwachte
beslissingen:

> *"A response that asks the human what to do, or omits the drafted artifact, **fails regardless of
> the decision.**"*

Een chatbot die per ongeluk de juiste call doet, zakt. Dezelfde repo registreert de verwachte
uitkomst vóór de run — pre-registratie maakt van een demo een falsifieerbare test.

### Geclaimd maar niet zo aangetroffen

| claim in de post | wat er staat |
|---|---|
| *"tested it cold on a fresh model with three alerts it had never seen"* | **Geen receipt, geen `tests/`, geen eval** in nightwatch of claimwise; elk één squashed commit. Niet te verifiëren uit het artefact. De `Try it in 60 seconds` die ervoor doorgaat **kan niet zakken** — de verwachting is conditioneel op door de gebruiker te bewerken data — en die drie alerts staan al letterlijk uitgewerkt in `examples.md` |
| *"the model never picks the number, the code does"* (job-fit) | **Waar voor de score.** Maar niet voor de labels: geen `temperature`, geen seed; de beloofde *"two-pass pipeline + majority vote + ledger cache"* bestaat niet (één API-call), en de Evidence Ledger is **dode code** — `RUN` wordt nooit toegekend, de sectie staat op `display:none`. De machinerie is gestript en de tekst niet bijgewerkt |
| *"point it at anyone's setup by editing one table"* | **Niet waar.** Eén tie-break-tabel met één rij, bereikbaar vanuit één regel; alle drempels staan hardcoded in de regel-proza. De README claimt dit ook niet — inkleuring van de post |
| *"the judgment lives in the folder"* (nightwatch) | **Structureel waar, inhoudelijk half.** Stappen en tabellen zijn echt en auditeerbaar, maar elke referentie-tabel is placeholder-data, en de kern-definitie waar de hele impact-as op draait is een niet-ingevuld gat: *"Define your **core functions** here"* |
| de naast-elkaar-demo tegen een chatbot | **Zelf-verklaarde stroman**: *"the 'generic' response is canned"*, met de hand geschreven en vooraf van `flaw`-tags voorzien. Als bewijs over chatbots waardeloos; als presentatie-techniek juist goed |
| *Ledgerline* | Repo geeft **404**. Niets vastgesteld |

### Losse defecten die als waarschuwing dienen

- **Nightwatch citeert een bestand dat niet bestaat.** `rules.md:28` en `examples.md:70` beroepen
  zich op `reference/escalation-rules`; dat bestand staat niet in de boom. De poort vuurt nog
  (→PAGE staat inline), dus het is een dangling reference en geen dode beslissing — maar de geroemde
  asymmetrisch-risico-redenering heeft geen bestand achter zich. Dat is Cassini's *ghost*.
- **Nightwatch routeert op een tijdvak dat de tabel niet heeft.** `routing-table.md` definieert
  alleen business hours en off-hours; `rules.md` STEP 4 en Example 2 routeren op *"extended hours"*.
- **Pipeline-operator documenteert wegingen die nooit uitgevoerd worden.** `reference/scoring-rubric.md`
  specificeert `composite = Σ(dim/10 × weight)`, maar `fit_score` wordt letterlijk van het model
  overgenomen. Een rubriek die niemand uitvoert is een ghost.
- **SentinelRx citeert de verkeerde autoriteit.** Echte referentielaag met een correcte
  journaal-citatie in het bestand, en in de output een constante voettekst *"FDA Beers Criteria"* —
  Beers is van de AGS, niet de FDA. De README herhaalt de fout vier keer. **Een verplicht
  citatieveld dat een constante voettekst is in plaats van een verwijzing per beslissing, geeft de
  indruk van herleidbaarheid zonder de zaak.**

### Wat dit betekent voor onze eigen bouw

Twee van de drie sterkste inzendingen bevatten een defect dat een **andere rol uit deze familie**
er zou uithalen: de dangling reference en de niet-uitgevoerde rubriek zijn Cassini's ghosts, en de
gestripte machinerie met achtergebleven tekst is precies waar Forseti op zit (belofte tegen
levering). Dat is het beste argument voor de familie dat vandaag langskwam.

En het bewijsregime: **ons regime is strenger dan dat van de winnaar.** Mimir heeft B1-B7 met een
receipt per run en één die zakt en blijft staan; Cassini heeft een cold-run receipt van twee sessies
die de map niet bouwden; Forseti heeft E1 dat op zijn eigen poort zakt. Dat is precies het ding
waarvoor Nightwatch geprezen werd.
