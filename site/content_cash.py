# Cash course content.
from content_fpa import L, Q

COURSE = {
    "id": "cash", "code": "C", "title": "Cash", "badge": "Cash", "duration": "About 4 hours", "status": "available",
    "audience": "Treasurers, cash managers, consultants.", "prereq": "Agentic finance, MCP, Data foundation",
    "summary": "Bank structure, categorisation, the cash position, receivables and payables, the cash forecast and payment controls.",
    "outcomes": [
        "Organise bank accounts by entity and by pool, the way treasury reads them.",
        "Categorise transactions so the position and forecast mean something.",
        "Manage receivables and payables, including intercompany, and reconcile them.",
        "Build a cash forecast from banks, invoices and the budget, and spot funding needs early.",
    ],
    "lab": "Practise in your own practice company, a copy of Halden Trading, which opens set up: six bank accounts with eleven months of statements, open invoices, and the ledger behind them.",
    "chapters": [
        {"code": "C1", "title": "Bank structure", "lessons": [
            L("C1.1", "Connecting your banks", 8,
              "Bring every bank account in, and know the checks that keep the data right.",
              """
Everything in Cash starts from the banks. There are two ways in.

**Connect the bank.** In Banking setup, choose *Connect a bank*, pick the bank and sign in on the bank's own page. The connection goes through a licensed provider under the open banking rules (PSD2 in Europe and the UK). It is **read-only**: K-φ reads balances and transactions, it cannot move money. Under PSD2 the consent lasts **90 days**; K-φ shows when it expires, and you renew it with the bank in a few clicks. A renewal reuses the same accounts: nothing is created twice.

**Import a statement.** For a bank K-φ cannot connect to, import its statement file: **CAMT.053**, **MT940**, **CSV** or **Excel**.

**The controls on every import.**

- **The right account.** The IBAN in the file decides the account. A file with an IBAN K-φ does not know, or with no IBAN, is not attached to an account by guesswork: you choose.
- **No duplicates.** A movement already in K-φ is skipped. The bank's own reference is the key; a CSV has none, so date, amount and description are used, and the import says how many lines it skipped. A CAMT.053 of a period you first loaded from a CSV replaces the CSV copies instead of adding to them.
- **The statement adds up.** When the file carries an opening and a closing balance, opening plus the movements must give the closing. If not, the import is refused rather than loading a broken statement.
- **What you deleted stays deleted** when the same statement comes again.

**Refresh any time.** A connected bank syncs on its own schedule. You can refresh at any moment: one connection with *Refresh* on its line in Banking setup, or all of them with *Sync now* on the Transactions page. Do it before a meeting or after a large payment.

**History.** Balances are kept **day by day**, and K-φ keeps the movements even when the bank only serves the last 90 days. That rebuilds the position on any past date: a month-end reconciliation, a covenant tested on cash at a date, a hard week to explain. After a consent was renewed late, check that the missing days were filled: a gap shows as a flat line, easy to mistake for a quiet week.
""",
              "In your practice company, read Halden Trading Ltd's cash at the banks on 31 January 2026, in GBP.",
              ["Bank connections are read-only; PSD2 consent is renewed every 90 days.", "Every import is checked: the account by IBAN, duplicates, the statement adding up.", "Refresh any time; balances are kept day by day."]),
            L("C1.2", "Accounts by entity and by pool", 7,
              "Set up the account structure treasury actually reads.",
              """
Once the accounts are in, give them a structure.

- **By entity.** Every account belongs to one legal company. This is what auditors and banks read.
- **By pool.** Accounts managed together, for example all GBP accounts swept into one, form a pool. This is how the treasurer reads cash day to day. In K-φ, a pool is an account group.

The same account appears in both views. Choose names people recognise: "HSBC GBP main" says more than an account number.

Accounts held with payment providers, such as Airwallex, are shown apart from bank accounts. They are not part of the bank account list, so they never inflate the bank position by mistake.
""",
              "In your practice company, check which entity each bank account belongs to.",
              ["Every account belongs to one entity.", "Pools group accounts managed together.", "Payment-provider accounts stay out of the bank list."]),
            L("C1.3", "Cash pooling", 10,
              "Understand how a cash pool works, why groups use one, and how to run one with Airwallex.",
              """
**What a cash pool is.** A group's cash sits in many accounts: one company has surplus while another draws on an overdraft, and the group pays interest on one side while earning little on the other. A cash pool brings those balances together around one **header account**.

**Three ways to pool.**

- **Zero balancing.** At the end of each day the bank sweeps every account to zero: surpluses go up to the header, deficits are covered from it. All the cash sits in one place.
- **Target balancing.** The same, but each account keeps a target balance (for example 25,000) to pay its own day-to-day outgoings.
- **Notional pooling.** No money moves: the bank adds the balances up to calculate interest. Simpler, but not offered everywhere, and banks charge for it.

**Why groups pool.**

- **Use the group's own cash before borrowing.** A surplus in one company funds a deficit in another instead of an overdraft.
- **Less interest and fewer fees.** Fewer overdrafts, fewer idle balances.
- **One view and one decision point.** The treasurer reads and invests from the header.
- **Funding where it is needed,** on the account that will actually be drawn.

Pooling across companies creates **intercompany loans**: each sweep is a loan between two group companies, to be recorded, with interest at an arm's-length rate. Agree this with tax and legal before the first sweep.

**Set the pool up in K-φ.** In Banking setup, *Account groups*, create a group for the pool and choose its header account. Then:

- the pool's balance reads at a glance on the header line;
- transfers between the header and the other accounts are categorised as internal movements, never as income or spending;
- funding needs show on the account that will be drawn.

**With Airwallex.** Each company connects its own Airwallex account in K-φ (Payments, Setup). Airwallex holds balances in several currencies and gives each one local bank details, so customers pay locally. Airwallex does not sweep for you: you run the pool by **target balancing**.

- In **Funding needs**, set a minimum balance per account (a default per entity, or one per account).
- K-φ lists every account below its minimum, **today or on a day the forecast shows**, how much it is short, and the account best placed to top it up.
- **Transfer** moves the money between the accounts.

Ask the treasurer how the pool works in practice, the bank's sweeps, target balances or manual transfers, and follow that: the setup should match what actually moves.
""",
              "In your practice company, create a pool for Halden Trading Ltd's two GBP accounts, with the Operating account as its header.",
              ["A header account gathers the pool's cash.", "Zero balancing, target balancing or notional pooling.", "Pools cut interest and borrowing; cross-company sweeps are intercompany loans.", "With Airwallex: minimums in Funding needs, then Transfer."]),
        ], "check": [
            Q("Why are payment-provider accounts kept out of the bank account list?", ["They are not real accounts", "So they never inflate the bank position by mistake", "Banks require it"], 1, "They are shown apart so the bank position stays what it says."),
            Q("A transfer from a pool's header to another pool account is...", ["Income", "Spending", "A movement inside the pool"], 2, "It changes neither the pool's total nor the group's."),
            Q("The same CAMT.053 statement is imported twice. What happens?", ["Every movement is doubled", "Movements already in K-\u03c6 are skipped", "The import is refused"], 1, "Each movement is matched by the bank's own reference and skipped when it is already there."),
            Q("Under target balancing, each account in the pool...", ["Is swept to zero every day", "Keeps a set balance; the rest goes to the header", "Never moves money"], 1, "Zero balancing empties the accounts; notional pooling moves nothing."),
        ]},
        {"code": "C2", "title": "Transactions", "lessons": [
            L("C2.1", "Categorisation rules", 7,
              "Categorise most transactions automatically, and correctly.",
              """
A cash position is only useful when transactions carry a **category**: customer receipts, supplier payments, payroll, tax, financing, intercompany.

Rules do most of the work. A rule matches on what a bank line contains (counterparty, reference, amount pattern) and assigns a category.

Write rules from the largest flows down:

1. Payroll and tax, which repeat and are easy to match.
2. The ten largest customers and suppliers.
3. Financing: loan repayments, interest, facility drawings.
4. Intercompany flows, matched on the group companies' names and accounts.

A good set of rules categorises most lines. The rest goes to review.
""",
              "In your practice company, open Cash, Forecast keys, and in the Classification rules box at the top write a rule with the category payroll. It must catch every payroll payment and nothing else: careful, the transfers to the payroll account mention payroll too. (Mapping rules are another thing: they assign accounts to companies.)",
              ["Categories make the position readable.", "Rules match counterparty, reference or pattern.", "Start with the largest, most regular flows."]),
            L("C2.2", "Checking the rules apply, and reviewing what remains", 7,
              "Make sure every rule does what you meant, and keep uncategorised transactions at zero.",
              """
**A saved rule is not yet an applied rule.** Get into the habit of checking, every time you add or change one.

1. **Save rules**, then press **Deduce from history**. Saving does not recompute: until you deduce, nothing below has moved.
2. **Read the share of movements unclassified.** It should fall after each rule. If it does not move, the rule matches nothing: check the field (description, counterparty or the bank's own category) and the exact text, spaces included.
3. **Read the basis of each line.**
   - *history*: the category's own movements decide the split.
   - *fallback*: there is not enough of them yet (fewer than 20 movements, or less than 6 months), so the entity's total split is used.
   - *only-account*: the company has one account; there is nothing to split.
4. **Test against the near misses.** A rule on "payroll" also catches "Transfer to payroll account": look for the lines your rule should not catch, not only the ones it should.

**Then review what remains.** What the rules miss goes to review. Review it on a fixed rhythm, daily or weekly depending on volume. For each line, decide:

- **Categorise it once** if it is a one-off.
- **Write or adjust a rule** if it will come back.

Track the share unclassified. It should trend to zero and stay there. An "Other" category that keeps growing is a review that is not happening.
""",
              "In your practice company, after your payroll rule, press Deduce from history and note the share of movements unclassified; then write one more rule and check that the share falls.",
              ["Save, then Deduce from history: a saved rule is not yet applied.", "The share unclassified must fall after each rule.", "history, fallback, only-account: read the basis.", "Test against the near misses."]),
            L("C2.3", "Intercompany movements", 7,
              "Stop intercompany flows from inflating the group position.",
              """
When Halden Trading Inc. pays Halden Trading Ltd, the money leaves one group account and arrives in another. For the group, nothing happened.

If both sides are categorised as ordinary receipts and payments, the group view shows money coming in and going out that never left the group. Totals of receipts and payments are inflated, and a forecast built on them is wrong.

So:

- **Categorise both sides as intercompany.**
- **Match them**: same amount (after conversion when the two accounts are in different currencies), the two group companies as counterparties, and dates a few days apart, not the same day.

**Why a few days: cash in transit.** Halden Trading Inc. sends 250,000 USD to Halden Trading Ltd on 30 September; it lands on 2 October. On 30 September the money has left one group account and not reached the other. Read from the banks alone, the group looks 250,000 poorer, although nothing was spent.

K-φ does not guess the transit. It comes from the three statuses of the cash worksheet (lesson C3.1) and the reconciliation that moves a line from one to the next:

- **EF · Estimated**: what history says. A transfer that recurs, such as the monthly management fee, is already in the recurring average of each account.
- **CF · Confirmed**: what you know is coming. In Cash, Cash forecasts, type the transfer once on Inc.'s account, 30 September, -250,000, with Halden Trading Ltd as third party. K-φ writes the other side itself: +250,000 on Ltd's account in the same currency, same date, linked to the first line. The pair adds nothing to the group: -250,000 and +250,000. A typed line replaces the recurring average on its account and day, so the transfer is not counted twice.
- **AC · Actual**: what the bank reports.

**The reconciliation.** A confirmed line is **paid** as soon as the bank shows a movement on the same account for the same amount, from three days before its date onwards. A paid line leaves the forecast, because the money is now in the bank balance; it stays listed with the movement that paid it. A line still unpaid after its date is not dropped: it moves to today and says how many days it is overdue.

Follow the transfer:

| | 29 September | 30 September | 2 October |
|---|---|---|---|
| Inc. | CF -250,000 | **AC** -250,000: the bank debit pays the line | AC -250,000 |
| Ltd | CF +250,000 | CF +250,000, still unpaid: **in transit** | **AC** +250,000: the bank credit pays the line |
| Group | unchanged | unchanged | unchanged |

The cash in transit is the unpaid side of an intercompany pair whose other side is already actual. Nothing to compute at month end: it is on the worksheet, in CF, on the receiving account, with its overdue days.

Without the typed line, 30 September shows only Inc.'s debit: the group is 250,000 short until 2 October. And if Ltd's credit never comes, the overdue days keep growing on that line: the transfer is chased before anyone has to explain a hole in the position.

Two conditions make it work: **both accounts are connected** (otherwise "not arrived" cannot be told from "not visible"), and the receiving company has an account in the transfer's currency (otherwise K-φ refuses the line rather than put the cash on the wrong account).
""",
              "In your practice company, find the management fee Halden Négoce SAS pays Halden Trading Inc. each month, and check how both sides are categorised.",
              ["For the group, intercompany is neither income nor spending.", "Categorise and match both sides.", "Type the transfer once: K-φ writes the other side.", "The unpaid side, after the other is actual, is the cash in transit."]),
            L("C2.4", "Rule suggestions with an assistant", 6,
              "Use an assistant to propose categorisation rules, and review them before they run.",
              """
Writing categorisation rules is repetitive: look at uncategorised lines, find a pattern, write a rule. An assistant is good at finding the patterns.

Export the uncategorised lines (or let a connected assistant read them through K-φ) and ask:

> Here are bank lines that have no category. Group them by pattern (counterparty, reference, amount). For each group, propose a rule and a category from this list: customer receipts, supplier payments, payroll, tax, financing, intercompany, other. Show three example lines per rule and say which lines no rule covers.

Then review before any rule runs:

- **Too broad?** A rule matching "PAYMENT" in the reference will catch half the bank.
- **Intercompany** must match group companies only (lesson C2.3).
- **Payroll and tax** lines may hold personal data; share only what the task needs (lesson A4.1).

You create the rules in K-φ yourself, after review. The assistant proposes; the rules you approve are what run.
""",
              "Export a few uncategorised bank lines you have, ask your assistant for rule proposals with the prompt above, and reject one that is too broad.",
              ["The assistant finds patterns and proposes rules.", "Review breadth, intercompany and personal data.", "You create the rules after review."]),
        ], "check": [
            Q("Which flows should rules cover first?", ["The rarest ones", "The largest and most regular", "Card payments"], 1, "Payroll, tax and the largest counterparties cover most of the volume."),
            Q("Both sides of an intercompany transfer are categorised as customer receipt and supplier payment. What is wrong in the group view?", ["Nothing", "Receipts and payments are both inflated", "The bank balance is wrong"], 1, "Money that never left the group shows as coming in and going out."),
        ]},
        {"code": "C3", "title": "Cash position", "lessons": [
            L("C3.1", "The cash worksheet", 10,
              "One screen for the group's cash, past and future, that you slice any way the question needs.",
              """
Every treasury team has the same Monday morning: download the bank statements, paste them into a spreadsheet, add the forecasts from three other files, convert the currencies, and hope nobody asks a question the layout cannot answer. The **cash worksheet** replaces that file. It is the screen you open first and the one you present from.

### One screen, past and future

At the top, three figures answer what management asks before anything else:

- **Cash today**: the bank balances of every account, with the date of the latest statement.
- **Lowest projected**: the lowest balance ahead in the range, and when it happens.
- **End of the range**: where the group lands at the last date you chose.

Below them, two charts share one time axis. The first is the **balance at the end of each period**: a solid line for what the banks report, a dashed line for what is projected, and a **Today** marker between the two. The second shows **cash in** (green) and **cash out** (red) for each period, with the **net** as a dot. A month where a large collection hides a larger payment run is visible at a glance, which a balance line alone never shows. Hover any period for its balance, what came in, what went out and the net.

### Three statuses, one projected balance

Every line in the worksheet carries a status:

| Status | What it is | Where it comes from |
|---|---|---|
| **AC** · Actual | The bank balance | Your bank connections and statements (lessons C1.1 to C1.3) |
| **CF** · Confirmed | Forecasts you can name | Open invoices, typed forecasts, transfers and payment runs in flight |
| **EF** · Estimated | What history says will happen | The recurring average of each account, net of what CF already covers |

Their total is the **projected balance**. Switch a status off with its button above the table and it leaves the table, the totals and the chart together. Keep **AC** alone to see what really happened; add **CF** to see what is committed; add **EF** for the full projection. The difference between the three answers the question every forecast meets: how much of this is certain?

### Slice and dice

The **Layout** decides what the rows are. Three are built in:

- **By status**: company › account › status. The default: each account, and under it what is actual, confirmed and estimated.
- **Multi-level**: branch country › bank › branch › account currency › company. The view for bank relationship reviews and country exposure: how much sits with each bank, in which country, in which currency.
- **By local currency**: the country's own currency, then the account currency. Cash held outside its home currency, the FX exposure, stands out.

Every level folds and unfolds; **Expand all** and **Collapse all** do it in one click.

The columns are periods. Choose **Days**, **Weeks** or **Months**, then a **Start** and **End** date, or a **Quick range**: next 2, 4 or 13 weeks, next 12 months, the last 4 or 13 weeks, the last 12 months, or 13 weeks back and 13 weeks ahead. The same range can span the past and the future, so the actuals and the forecast are read on one axis.

Three more controls narrow the view:

- **Company**: the whole group, a sub-group with its subsidiaries, or one company.
- **Currency**: every figure converted to the currency you choose, at the rates shown under the table with their date.
- **Scale**: **Log** when one entity is ten times the size of the others, so the small ones still show their trend.

Click a period header to **sort** the rows by their amounts in that period: the largest balances, or the largest drops, come to the top.

### Every figure opens

Click any figure in the table, or any period on the chart, and the worksheet shows what is behind it:

1. the **opening balance** at the end of the previous period;
2. what **came in** and what **went out**;
3. the **closing balance**;
4. every **movement** of the period, largest first, with its date, description, counterparty and account, in the account's currency and in the one you chose.

A number nobody can explain is a number nobody trusts. Here every figure explains itself, down to the bank line, in two clicks.

### Why it beats the spreadsheet

- **Always current.** Refresh the banks and the worksheet follows; nobody pastes anything.
- **One source.** The same movements feed the forecast, the categories and the position, so the figures agree everywhere.
- **Any question, same screen.** By bank for the bank review, by currency for FX, by status for the forecast review, by week for the cash committee.
- **Traceable.** Every total opens on its lines.

### Habits that make it work

Agree with the treasurer on two or three views and use them every week: for example, **By status in weeks over the next 13 weeks** for the cash committee, and **Multi-level in months over the last 12 months** for the quarterly bank review. Read them in the same order each time. The figures then compare from one week to the next, and a change stands out.

Watch the alert above the table: when an account is projected to go below zero, the worksheet names it, with the date and the amount, before it happens.
""",
              "In your practice company, open the cash worksheet in weeks from 1 May 2026 to 31 January 2027, layout By status. Switch off CF and EF to read the actuals alone, then switch to Multi-level in months and click the August 2026 figure of Halden Négoce SAS: which movement is the largest?",
              ["Cash today, lowest projected and end of range answer the first questions.", "AC, CF and EF add up to the projected balance; switch each on or off.", "Layouts, periods, ranges, currency and company slice the same data.", "Every figure opens on its movements."]),
            L("C3.2", "Presenting the position", 5,
              "Give management the position in three lines.",
              """
Management rarely wants the worksheet. It wants three things:

1. **Cash today**, by entity and in total, in one currency.
2. **What changed** since the last report, and why: the two or three largest movements.
3. **What is coming**: the lowest point in the next weeks, and when.

Use the same layout every time, so the reader learns where to look. State the exchange rates and their date when you convert currencies.
""",
              "In your practice company, write the three-line position for the group as of the last statement date, 31 October 2026.",
              ["Cash today, what changed, what is coming.", "Same layout every time.", "State exchange rates and their date."]),
        ], "check": [
            Q("What separates actuals from forecast on the worksheet chart?", ["The colour of the bars", "Today's date", "Nothing"], 1, "The chart always shows the real current date."),
            Q("What does management need first from a cash report?", ["The full worksheet", "Cash today, what changed, what is coming", "Every transaction"], 1, "Three lines, in the same layout each time."),
        ]},
        {"code": "C4", "title": "Receivables and payables", "lessons": [
            L("C4.1", "One data model with FP&A", 6,
              "Use the same entities, business units and third parties for invoices as for the ledger.",
              """
Invoices share FP&A's data model. The same top-bar selectors apply: entity, business unit, third party, currency, units.

One point needs care: **payer and payee swap** between receivables and payables.

- In a **receivable**, our entity is the payee; the third party pays us.
- In a **payable**, our entity is the payer; we pay the third party.

Because the third party is the same object in the ledger and in the invoices, you can go from a DSO to the customers behind it, and from a supplier's invoices to its ledger account.
""",
              "In your practice company, filter Halden Trading Inc.'s receivables on the customer that buys from all three companies, then open that customer in FP&A.",
              ["Invoices use the same selectors as FP&A.", "Payer and payee swap between AR and AP.", "Third parties link invoices and ledger."]),
            L("C4.2", "Direction and intercompany rules", 7,
              "Know how K-φ decides whether a document is a receivable, a payable or intercompany.",
              """
When an invoice file names two parties, K-φ decides the direction:

- A **group company being paid** makes it a **receivable**.
- A **group company paying a third party** makes it a **payable**. If that third party does not exist yet, it is created.
- If **both parties are group companies**, the document is **intercompany**.

Intercompany invoices matter twice: they must not count in group receivables and payables, and they explain intercompany bank flows (lesson C2.3).

When the direction looks wrong, check the parties' names first. A group company spelled differently in the file is the most common cause.
""",
              "In your practice company, find invoices between two group companies and check they are flagged intercompany.",
              ["Group company paid: receivable. Group company paying: payable.", "Both parties in the group: intercompany.", "Wrong direction usually means a name mismatch."]),
            L("C4.3", "Import mappings", 5,
              "Handle files from any system, and teach K-φ once.",
              """
Invoice files come in many formats, from different accounting systems. K-φ accepts varied exports and maps their columns to its own fields.

When neither party in a document is recognised, a **mapping to a group company is missing**. The import asks which company it is, once, and remembers the answer for the next import.

Review those questions carefully on the first import. A wrong answer is remembered too, and it will send every later document from that source to the wrong company.
""",
              "Take an invoice export you have and list which parties a first import would ask you to map.",
              ["Varied export formats are accepted.", "Unknown parties: the import asks once and remembers.", "A wrong answer is remembered too; check the first import."]),
            L("C4.4", "Reconciliation and tolerances", 6,
              "Match payments to invoices and see what is still open.",
              """
The receivables and payables ledgers show, for each invoice, its **status**, the **date it was paid**, and whether it is **reconciled** with a bank movement.

Matching follows a **tolerance**, set in percent or as an amount, in the ledgers' match settings. A tolerance absorbs bank fees and small differences; too wide a tolerance matches the wrong payments.

A good starting point: a small fixed amount for bank fees, and no percentage until the client asks for one. Look at what remains unmatched each week; it is where disputes and errors hide.

You match customer receipts to invoices from the receivables ledger, not from the payments screen.
""",
              "In your practice company, find the oldest open receivable of Halden Négoce SAS and note how many days it is overdue.",
              ["Each invoice shows status, paid date and reconciliation.", "Tolerance in percent or amount; keep it narrow.", "Review what remains unmatched each week."]),
        ], "check": [
            Q("Halden Trading Ltd pays Halden Négoce SAS for goods. What is the document?", ["A receivable", "A payable", "Intercompany"], 2, "Both parties are group companies."),
            Q("You answered a mapping question wrongly on the first import. What happens next time?", ["K-φ asks again", "The wrong answer is reused", "The import fails"], 1, "Answers are remembered, so check them on the first import."),
        ]},
        {"code": "C5", "title": "Cash forecast", "lessons": [
            L("C5.1", "What the forecast combines", 7,
              "Know every input of the cash forecast.",
              """
The cash forecast brings together:

- **Bank balances and transactions**, the starting point;
- **Open receivables and payables**, with their due dates;
- **The FP&A budget and ledger**, mapped to cash categories;
- **Known movements** the treasurer types or pastes in: a tax payment, a loan repayment, a dividend. Each has a date, a signed amount and an account, and can repeat. When the other party is a group company, K-φ adds the mirror line in that company and keeps the two linked.

Each input covers a different horizon. Bank and invoices are precise for the coming weeks. The budget takes over further out.

The usual view for treasury is **13 weeks**, week by week: long enough to see a quarter-end, short enough to stay precise.

When a forecast surprises you, find which input drives the surprise before you change anything.
""",
              "In your practice company, open the cash forecast and identify which input drives the next four weeks.",
              ["Banks, invoices, budget and known movements.", "Invoices for the near term, budget further out.", "Find the driving input before changing anything."]),
            L("C5.2", "Category rules and versions", 6,
              "Keep the cash forecast reproducible.",
              """
Each cash category follows a **saved, versioned rule**: from open invoices, from the budget with a payment delay, a fixed amount, a schedule.

The same inputs always give the same forecast. When the forecast moves, either an input changed (a new bank statement, new invoices) or a rule changed. Both are recorded.

Keep one rule per category and write down why it was chosen. "Payroll: budget, paid on the 25th" is enough.
""",
              "In your practice company, change the rule for supplier payments and compare the forecast before and after.",
              ["Each category has one saved, versioned rule.", "Same inputs, same forecast.", "Write down why each rule was chosen."]),
            L("C5.3", "Funding needs and overdraft windows", 7,
              "Spot when an entity will run short, and for how long.",
              """
When an entity's forecast goes below zero, K-φ shows a **funding need**: an **overdraft window** with a start date and an end date. The end date can be open if the forecast never recovers.

For each window, the treasurer needs three answers:

1. **How much**, at the lowest point.
2. **From when to when.**
3. **How to fund it**: a transfer from another entity, a facility drawing, a delayed payment.

Look at funding needs by entity, not only for the group. A group in surplus can still have one company that cannot pay its suppliers.
""",
              "In your practice company, open Funding needs and note the first window, if there is one: entity, start, end, amount.",
              ["A funding need shows start and end dates.", "The end date can be open.", "Read funding needs per entity, not only for the group."]),
        ], "check": [
            Q("The group forecast is positive. Can an entity still have a funding need?", ["No", "Yes", "Only in another currency"], 1, "A group surplus does not pay one company's suppliers."),
            Q("What does an overdraft window with no end date mean?", ["A display bug", "The forecast never recovers within the horizon", "The overdraft is approved"], 1, "The need does not close inside the forecast horizon."),
        ]},
        {"code": "C6", "title": "Payments and controls", "lessons": [
            L("C6.1", "Payment runs and approvals", 6,
              "Pay suppliers from where the payables are.",
              """
Payments sit with payables: a **payment run** picks the invoices to pay, the beneficiaries and the account to pay from, then goes for **approval** and **signature**.

Paying a supplier invoice and moving cash between group companies use the same mechanism, with the same controls.

Before a run, check:

- the balance on the paying account, against the forecast;
- beneficiaries added or changed since the last run;
- invoices disputed or not yet approved.

Changed beneficiary details are the most common route for payment fraud. K-φ pays a new beneficiary, or one whose account changed, only 24 hours after another person approved it. Use that time: confirm the change by a call to a known number, not by replying to the email that asked for it.
""",
              "In your practice company, open Payments and note what has to be in place before a first payment run can be prepared, approved and signed.",
              ["Payment runs live with payables.", "Supplier payments and group transfers share one mechanism.", "Confirm changed bank details by phone."]),
            L("C6.2", "Two signers by default", 5,
              "Apply the payment control auditors look at first.",
              """
K-φ separates every step of a payment run, and enforces it in the system, not in a policy document:

- The person who **prepares** a run cannot approve it or sign it.
- The **approver** cannot sign it.
- The run is executed only after **two different signers**, each within their own **signing limit**. "No limit" does not exist: a signer without a limit cannot sign.
- A change to anyone's payment rights takes effect only when a **second administrator** confirms it.

The consequence is deliberate: a tenant with a single user cannot pay. Like a bank, it needs a second person.

Review who can sign, and their limits, each quarter, along with the roles review. A signer who has left the company is still a signer until someone removes them.
""",
              "In your practice company, open Cash, Payment setup, Payment rights and check that nobody can both prepare and sign.",
              ["Preparer, approver and two signers are four different people.", "Every signer has a limit; rights changes need a second admin.", "Review signers and limits every quarter."]),
        ], "check": [
            Q("A supplier emails new bank details. What do you do?", ["Update them", "Confirm by calling a known number", "Reply to the email to confirm"], 1, "Changed bank details are the most common fraud route."),
            Q("Maya prepared a payment run. What can she do with it?", ["Approve it", "Sign it", "Neither; others approve and sign"], 2, "The preparer can neither approve nor sign; the run needs an approver and two other signers."),
        ]},
    ],
}
