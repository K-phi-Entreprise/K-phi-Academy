"""The free 13-week cash flow template linked from guides/13-week-cash-flow.html (owner, 2026-12-07).
Run: python3 site/tools/make_cf13_template.py  ->  site/static/templates/13-week-cash-flow-template.xlsx"""
import os, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.formatting.rule import FormulaRule

OUT = os.path.join(os.path.dirname(__file__), "..", "static", "templates", "13-week-cash-flow-template.xlsx")
F = "Arial"
BLUE, BLACK, GREEN = Font(name=F, color="0000FF"), Font(name=F), Font(name=F, color="008000")
BOLD = Font(name=F, bold=True)
TITLE = Font(name=F, bold=True, size=14)
FILL = PatternFill("solid", fgColor="FFFF00")
HEAD = PatternFill("solid", fgColor="DDE3EE")
TOP = Border(top=Side(style="thin"))
MONEY = '#,##0;(#,##0);"-"'
W = 13

wb = Workbook()
ws = wb.active; ws.title = "13-week forecast"
rp = wb.create_sheet("Receivables & payables")
fa = wb.create_sheet("Forecast vs actual")
for s in (ws, rp, fa):
    s.sheet_view.showGridLines = False

# ---------- forecast ----------
ws["A1"] = "13-week cash flow forecast"; ws["A1"].font = TITLE
ws["A2"] = "Yellow cells are yours to fill (blue text = inputs). Black cells are formulas. Amounts in your reporting currency."
ws["A2"].font = Font(name=F, italic=True, color="555555")
ws.column_dimensions["A"].width = 34
for c in range(2, W + 3): ws.column_dimensions[L(c)].width = 12

ws["A4"] = "Week"; ws["A5"] = "Week starting (Monday)"
for i in range(W):
    col = L(2 + i)
    ws[f"{col}4"] = i + 1
    ws[f"{col}5"] = datetime.date(2027, 1, 4) if i == 0 else f"={L(1 + i)}5+7"
    ws[f"{col}5"].number_format = "dd mmm yy"
    for r in (4, 5):
        ws[f"{col}{r}"].font = BOLD if r == 4 else (BLUE if i == 0 else BLACK)
        ws[f"{col}{r}"].fill = HEAD if r == 4 else (FILL if i == 0 else PatternFill())
        ws[f"{col}{r}"].alignment = Alignment(horizontal="center")
ws["O4"] = "13 weeks"; ws["O4"].font = BOLD; ws["O4"].fill = HEAD
ws["A4"].font = BOLD; ws["A4"].fill = HEAD
ws["B5"].comment = None

rows = [  # (row, label, kind, example per week or formula maker)
    (7, "Opening cash", "open", None),
    (9, "Receipts", "head", None),
    (10, "Customer collections", "sumif", "Receivable"),
    (11, "Other receipts (refunds, asset sales)", "input", [0] * 6 + [15000] + [0] * 6),
    (12, "Loan drawdowns", "input", [0] * 13),
    (13, "Total receipts", "total", (10, 12)),
    (15, "Disbursements", "head", None),
    (16, "Supplier payments", "sumif", "Payable"),
    (17, "Payroll and social charges", "input", [0, 0, 0, 62000, 0, 0, 0, 62000, 0, 0, 0, 0, 62000]),
    (18, "Rent and fixed costs", "input", [9500, 0, 0, 0, 9500, 0, 0, 0, 9500, 0, 0, 0, 0]),
    (19, "Taxes", "input", [0, 0, 0, 0, 0, 0, 21000, 0, 0, 0, 0, 0, 0]),
    (20, "Interest and loan repayments", "input", [0, 0, 0, 8000, 0, 0, 0, 8000, 0, 0, 0, 0, 8000]),
    (21, "Capital spending", "input", [0] * 13),
    (22, "Total disbursements", "total", (16, 21)),
    (24, "Net cash flow", "net", None),
    (25, "Closing cash", "close", None),
    (27, "Minimum cash level", "min", None),
    (28, "Headroom over minimum", "head2", None),
]
for r, label, kind, arg in rows:
    ws[f"A{r}"] = label
    ws[f"A{r}"].font = BOLD if kind in ("head", "total", "close", "open") else Font(name=F)
    for i in range(W):
        col = L(2 + i); cell = ws[f"{col}{r}"]; cell.number_format = MONEY
        if kind == "open":
            if i == 0: cell.value = 250000; cell.font = BLUE; cell.fill = FILL
            else: cell.value = f"={L(1 + i)}25"; cell.font = BOLD
        elif kind == "sumif":
            cell.value = f"=SUMIFS('Receivables & payables'!$D:$D,'Receivables & payables'!$A:$A,\"{arg}\",'Receivables & payables'!$E:$E,{col}$4)"
            cell.font = GREEN
        elif kind == "input":
            cell.value = arg[i]; cell.font = BLUE; cell.fill = FILL
        elif kind == "total":
            cell.value = f"=SUM({col}{arg[0]}:{col}{arg[1]})"; cell.font = BOLD; cell.border = TOP
        elif kind == "net":
            cell.value = f"={col}13-{col}22"
        elif kind == "close":
            cell.value = f"={col}7+{col}24"; cell.font = BOLD; cell.border = TOP
        elif kind == "min":
            cell.value = "=$B$30" ; cell.font = BLACK
        elif kind == "head2":
            cell.value = f"={col}25-{col}27"
    if kind in ("sumif", "input", "total", "net"):
        ws[f"O{r}"] = f"=SUM(B{r}:N{r})"; ws[f"O{r}"].number_format = MONEY; ws[f"O{r}"].font = BOLD
ws["O7"] = "=B7"; ws["O7"].number_format = MONEY; ws["O7"].font = BOLD
ws["O25"] = "=N25"; ws["O25"].number_format = MONEY; ws["O25"].font = BOLD
ws["A30"] = "Minimum cash you want to keep"; ws["A30"].font = BOLD
ws["B30"] = 100000; ws["B30"].font = BLUE; ws["B30"].fill = FILL; ws["B30"].number_format = MONEY
ws["A31"] = "Weeks below the minimum"; ws["A31"].font = BOLD
ws["B31"] = "=COUNTIF(B28:N28,\"<0\")"
ws["A32"] = "Lowest closing cash"; ws["A32"].font = BOLD
ws["B32"] = "=MIN(B25:N25)"; ws["B32"].number_format = MONEY
red = PatternFill("solid", fgColor="F8C9C9")
ws.conditional_formatting.add("B28:N28", FormulaRule(formula=["B28<0"], fill=red))
ws.conditional_formatting.add("B25:N25", FormulaRule(formula=["B25<$B$30"], fill=red))
ws["A34"] = ("How to use: roll it every week. Drop the week just passed, add a new week 13, and replace the opening cash "
             "with the bank balance. Collections and supplier payments come from the second tab; everything else is typed here.")
ws["A34"].font = Font(name=F, italic=True, color="555555")
ws["A35"] = "Example figures are illustrative; replace them with your own."
ws["A35"].font = Font(name=F, italic=True, color="555555")
ws.freeze_panes = "B6"

# ---------- receivables & payables ----------
rp["A1"] = "Open receivables and payables, by the week the cash is expected"; rp["A1"].font = TITLE
rp["A2"] = ("Type is Receivable or Payable. Expected week is 1 to 13 (week 1 = the first week of the forecast). "
            "Place each receivable by the customer's real payment delay, not the invoice terms.")
rp["A2"].font = Font(name=F, italic=True, color="555555")
hdr = ["Type", "Counterparty", "Invoice", "Amount", "Expected week", "Due date (for reference)"]
for i, h in enumerate(hdr):
    c = rp.cell(row=4, column=1 + i, value=h); c.font = BOLD; c.fill = HEAD
widths = [14, 26, 14, 14, 15, 22]
for i, w in enumerate(widths): rp.column_dimensions[L(1 + i)].width = w
ex = [("Receivable", "Northwind Retail", "INV-1041", 48000, 2, datetime.date(2026, 12, 31)),
      ("Receivable", "Harbor Foods", "INV-1046", 36500, 4, datetime.date(2027, 1, 10)),
      ("Receivable", "Blue Ridge Supply", "INV-1050", 52000, 6, datetime.date(2027, 1, 20)),
      ("Receivable", "Northwind Retail", "INV-1058", 41000, 9, datetime.date(2027, 2, 5)),
      ("Payable", "Atlas Components", "PO-7781", 39000, 3, datetime.date(2027, 1, 15)),
      ("Payable", "Metro Logistics", "PO-7790", 12500, 5, datetime.date(2027, 1, 30)),
      ("Payable", "Atlas Components", "PO-7802", 41000, 8, datetime.date(2027, 2, 14))]
for r, row in enumerate(ex, start=5):
    for i, v in enumerate(row):
        c = rp.cell(row=r, column=1 + i, value=v); c.font = BLUE; c.fill = FILL
        if i == 3: c.number_format = MONEY
        if i == 5: c.number_format = "dd mmm yy"
rp["A14"] = "Add rows below as needed; the forecast tab reads columns A, D and E."
rp["A14"].font = Font(name=F, italic=True, color="555555")
rp.freeze_panes = "A5"

# ---------- forecast vs actual ----------
fa["A1"] = "Forecast versus actual closing cash"; fa["A1"].font = TITLE
fa["A2"] = "Type the actual bank balance at the end of each week. Large gaps point to a wrong assumption, often customer payment delays."
fa["A2"].font = Font(name=F, italic=True, color="555555")
for i, h in enumerate(["Week", "Week starting", "Forecast closing cash", "Actual closing cash", "Gap", "Gap %"]):
    c = fa.cell(row=4, column=1 + i, value=h); c.font = BOLD; c.fill = HEAD
for i, w in enumerate([8, 14, 22, 22, 14, 10]): fa.column_dimensions[L(1 + i)].width = w
for k in range(W):
    r = 5 + k; col = L(2 + k)
    fa[f"A{r}"] = k + 1
    fa[f"B{r}"] = f"='13-week forecast'!{col}5"; fa[f"B{r}"].number_format = "dd mmm yy"; fa[f"B{r}"].font = GREEN
    fa[f"C{r}"] = f"='13-week forecast'!{col}25"; fa[f"C{r}"].number_format = MONEY; fa[f"C{r}"].font = GREEN
    d = fa[f"D{r}"]; d.number_format = MONEY; d.font = BLUE; d.fill = FILL
    if k == 0: d.value = 236000
    fa[f"E{r}"] = f'=IF(D{r}="","",D{r}-C{r})'; fa[f"E{r}"].number_format = MONEY
    fa[f"F{r}"] = f'=IF(OR(D{r}="",C{r}=0),"",E{r}/C{r})'; fa[f"F{r}"].number_format = "0.0%"
fa.freeze_panes = "A5"

for s in (ws, rp, fa):
    for row in s.iter_rows():
        for c in row:
            if c.font and c.font.name != F:
                c.font = Font(name=F, bold=c.font.bold, italic=c.font.italic, color=c.font.color, size=c.font.size)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
wb.save(OUT)
print(OUT)
