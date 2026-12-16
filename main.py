import os

ENTRY = """REFUND HUNTER — Sheets/Excel, paste F1 (A bought, B item, C paid, D now):
="Claim $"&TEXT(SUMPRODUCT((TODAY()-A2:A500<=30)*(TODAY()-A2:A500>=0)*(D2:D500>0)*(C2:C500>D2:D500)*(C2:C500-D2:D500)),"0.00")&" — "&SUMPRODUCT((TODAY()-A2:A500<=30)*(TODAY()-A2:A500>=0)*(D2:D500>0)*(C2:C500>D2:D500))&" drops to file"
Example, run 31 Mar: A bought | B item | C paid | D now
10 Mar | TV | 800 | 650
1 Mar | Sofa | 500 | 420
28 Feb | Bike | 300 | 200
20 Mar | Lamp | 60 | (blank)
25 Mar | Desk | 200 | 200
F1 -> Claim $230.00 — 2 drops to file (150+80; Bike day 31, Lamp unpriced, Desk flat)
When: 500 receipts, 30-day price-match — paste today's prices in D once; one cell totals every refund still claimable instead of an hour re-checking receipts before windows close.
Checklist: A real dates not text (breaks TODAY()-A); C/D numbers not "$800" (text errors); blank D skipped by D>0, never free; day 30 counts, 31 doesn't — change both 30s for 14/60-day policy; extend all ranges together past 500."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
