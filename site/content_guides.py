# Guides: public pages that answer what treasurers and FP&A people search for (owner, 2026-12-07, after Bing showed
# only brand searches: "ok go for it"; texts approved in the doc "Academy search pages: three drafts"). Each guide is
# useful on its own and mentions K-φ only at the end. Markdown, rendered by build.py into /guides/<slug>.html.

GUIDES = [
    {
        "slug": "13-week-cash-flow",
        "title": "13-Week Cash Flow Forecast: How to Build One From Your Ledger",
        "desc": "What a 13-week cash flow forecast is, how to build it week by week from the general ledger, and how to keep it accurate. Free template.",
        "h1": "The 13-week cash flow forecast, built from your general ledger",
        "md": """A 13-week cash flow forecast shows, week by week, the cash a company will receive and pay over the next quarter, and the balance it will hold at the end of each week. It is the standard short-term view used by treasurers, lenders and boards, because 13 weeks is long enough to see a shortfall coming and short enough to forecast from real invoices and commitments.

## What it contains

Each week has four lines, read top to bottom:

1. Opening cash: the bank balance at the start of the week.
2. Receipts: customer collections, plus any other cash in (loan drawdowns, asset sales, tax refunds).
3. Disbursements: suppliers, payroll, rent, taxes, interest and loan repayments, capital spending.
4. Closing cash: opening cash plus receipts minus disbursements. It becomes next week's opening cash.

The forecast uses the direct method: it lists cash movements as they will hit the bank, not profit. A company can be profitable and still run out of cash in week 7.

## Building it from the general ledger

The general ledger already holds most of what the forecast needs.

- **Opening cash:** the closing balance of the bank accounts in the ledger, checked against the bank statements.
- **Customer receipts:** the open receivables, each placed in the week it is expected to be paid. Use each customer's actual payment delay, measured from past invoices and payments, rather than the contractual terms.
- **Supplier payments:** the open payables, placed in the week you plan to pay them.
- **Payroll, rent and other fixed costs:** the amounts and dates the ledger shows month after month.
- **Taxes and debt service:** due dates from the tax calendar and the loan agreements.
- **New sales and purchases:** for weeks beyond today's invoices, a run rate from recent months or the budget, adjusted for known events.

## Keeping it accurate

- Roll it every week: drop the week just passed, add week 14, update with the new bank balance.
- Compare each week's forecast with what actually happened. Large gaps point to a wrong assumption, often customer payment delays.
- Keep the minimum cash level visible. The forecast's job is to show the week where cash falls under it, early enough to act: chase a customer, delay a payment, draw on a facility.

## Template

[Download the free 13-week cash flow template (Excel)](../templates/13-week-cash-flow-template.xlsx): one tab with the weekly grid above, one tab for receivables and payables by expected week, one tab comparing forecast with actual.

## Doing it without rebuilding it every week

K-φ builds the 13-week view directly from your general ledger: open invoices placed by each customer's measured payment behaviour, recurring costs from the ledger's own history, and the bank balance as the starting point. The K-φ Academy's [FP&A path](../paths/fpa.html) shows how, on a practice company, for free.
""",
    },
    {
        "slug": "free-certification",
        "title": "Free Treasury and FP&A Certification Online: AI for Finance Teams",
        "desc": "Free, self-paced courses on AI agents in treasury and FP&A, with hands-on practice on a live company, a named credential you can share on LinkedIn, and a treasury course worth 3 CTP credits.",
        "h1": "Free treasury and FP&A certification",
        "md": """The K-φ Academy offers free, online, self-paced certifications for treasurers, cash managers, controllers and FP&A teams. Each path ends with a named credential, verifiable online and shareable on LinkedIn. There is no fee, no trial and no sales call.

## The paths

| Path | For | Length | Credential |
| --- | --- | --- | --- |
| [Agentic AI in Treasury](../paths/treasury-ai.html) | Treasurers, cash managers, finance teams | About 5 hours | Named certificate, 3 CTP credits |
| [K-φ AI Foundation](../paths/practitioner.html) | Anyone starting with AI in finance | About 5 hours | K-φ AI Foundation |
| [K-φ Agentic FP&A](../paths/fpa.html) | Controllers and FP&A teams | About 8 hours, after AI Foundation | K-φ Agentic FP&A |

Agentic AI in Treasury uses no K-φ material: it teaches how AI agents fit into treasury work, on a neutral practice dataset. CTP and FPAC holders report its 3 credits under AFP's independent study rules.

## What you learn

- What an AI agent is, and where it helps or fails in finance work.
- How assistants such as Claude connect to finance systems through MCP, and what that means for data access and control.
- How to structure ledger and bank data so that forecasts and analyses can be trusted.
- For FP&A: building budgets, variance analysis and cash forecasts with an AI assistant in the loop.

## How it works

- **Practice on a real company, not slides.** Each learner gets a practice company and does the work: imports, settings, forecasts. The platform checks each step.
- **A practical exam.** You answer real questions from the set-up you built, and you pass with more than 80% of checks right.
- **Your progress is kept.** Stop at any point and pick up where you left off.

## Start

[Sign up free at academy.k-phi.com](../). The first path, K-φ AI Foundation, takes about five hours.
""",
    },
    {
        "slug": "dso-dpo-dio",
        "title": "DSO, DPO and DIO: Formulas, a Worked Example and the Usual Mistakes",
        "desc": "How to calculate days sales outstanding, days payable outstanding and days inventory outstanding from your general ledger, and the cash conversion cycle they add up to.",
        "h1": "DSO, DPO and DIO, calculated from your ledger",
        "md": """DSO, DPO and DIO measure, in days, how long cash stays tied up in customers, suppliers and stock. Together they give the cash conversion cycle: the number of days between paying for what you sell and collecting the cash for it.

## The formulas

- **DSO** (days sales outstanding) = trade receivables ÷ revenue × days in the period
- **DPO** (days payable outstanding) = trade payables ÷ cost of goods sold × days in the period
- **DIO** (days inventory outstanding) = inventory ÷ cost of goods sold × days in the period
- **Cash conversion cycle** = DSO + DIO − DPO

## A worked example

One quarter (90 days), figures from the general ledger:

| Item | Amount (USD) | Ledger source |
| --- | --- | --- |
| Revenue | 1,200,000 | Revenue accounts, quarter total |
| Cost of goods sold | 720,000 | COGS accounts, quarter total |
| Trade receivables | 520,000 | Receivables account, quarter-end balance |
| Trade payables | 320,000 | Payables account, quarter-end balance |
| Inventory | 240,000 | Inventory accounts, quarter-end balance |

- DSO = 520,000 ÷ 1,200,000 × 90 = 39 days
- DPO = 320,000 ÷ 720,000 × 90 = 40 days
- DIO = 240,000 ÷ 720,000 × 90 = 30 days
- Cash conversion cycle = 39 + 30 − 40 = 29 days

The company waits 29 days, on average, between paying its suppliers and collecting from its customers. Every day cut from that cycle releases about 1,200,000 ÷ 90 = 13,300 USD of cash.

## The usual mistakes

- **Mixing periods.** Revenue for a year with days for a quarter, or the reverse. The revenue and the days must cover the same period.
- **Including VAT on one side only.** Receivables usually include VAT or sales tax; revenue does not. Remove the tax from receivables, or add it to revenue.
- **Using a single closing balance in a seasonal business.** A December balance can make DSO look far better or worse than the year. Use the average of monthly balances.
- **Putting all payables against cost of goods sold.** Payables also hold rent, services and capital spending. For a fair DPO, use the trade payables that match the cost of goods sold, or divide all payables by all purchases.
- **Reading DSO as a payment delay.** DSO is a ratio of balances. A customer's real payment delay comes from matching each invoice with its payment, and it often tells a different story.

## From ratios to a cash forecast

K-φ calculates DSO, DPO and DIO directly from your general ledger, per company and per month, and uses each customer's measured payment delay to place collections in the cash forecast. The free [K-φ Academy](../) shows how, on a practice company. See also: [the 13-week cash flow forecast](13-week-cash-flow.html).
""",
    },
]
