# Live API code/name check

Checked against `mfapi.in` on **2026-12-18**. This is separate from the internal consistency check between the supplied `fund_master.csv` and `nav_history.csv`.

## Codes written in the assignment vs current API metadata

| Code in assignment | Current `meta.scheme_name` returned by that code | Result |
|---:|---|---|
| 125497 | SBI SMALL CAP FUND - Direct Plan - Growth | Does not match HDFC Top 100 Direct |
| 119551 | Aditya Birla Sun Life Banking & PSU Debt Fund - Direct Plan - IDCW-Re-investment | Does not match SBI Bluechip |
| 120503 | Axis ELSS- Tax Saver Fund - Direct Plan - Growth Option | Does not match ICICI Bluechip |
| 118632 | Nippon India Large Cap Fund - Direct Plan - Growth Option | Fund family matches; plan differs from the supplied fund master, which labels 118632 as Regular |
| 119092 | HDFC Money Market Fund - Direct Plan - Growth Option | Does not match Axis Bluechip |
| 120841 | Quant Mid Cap Fund - Direct Plan - Growth Option | Does not match Kotak Bluechip |

Do **not** label NAV data fetched under these six codes as the named funds without resolving this discrepancy. The name check in `live_nav_fetch.py` is designed to prevent this kind of silent mislabeling.

## Name-verified current codes used by `live_nav_fetch.py`

The five comparison schemes use Regular Plan - Growth to match the plan in the provided `fund_master.csv`; HDFC is Direct Plan - Growth as requested. Fund names have been renamed in the current API (for example, “Bluechip” is now shown as “Large Cap”).

| Target in assignment | Current API name | Current API code |
|---|---|---:|
| HDFC Top 100 Direct | HDFC Large Cap Fund - Direct Plan - Growth Option | 119018 |
| SBI Bluechip (Regular Growth) | SBI Large Cap Fund - Regular Plan - Growth | 103504 |
| ICICI Bluechip (Regular Growth) | ICICI Prudential Large Cap Fund (erstwhile Bluechip Fund) - Regular Plan - Growth | 108466 |
| Nippon Large Cap (Regular Growth) | Nippon India Large Cap Fund - Regular Plan - Growth Option | 106235 |
| Axis Bluechip (Regular Growth) | Axis Large Cap Fund - Regular Plan - Growth Option | 112277 |
| Kotak Bluechip (Regular Growth) | Kotak Large Cap Fund - Regular Plan - Growth | 114458 |

If your instructor requires the **literal code numbers from the brief**, show them this discrepancy and ask which source should take precedence. Keep both `brief_code` and `scheme_code` in the live CSV so the correction is auditable.
