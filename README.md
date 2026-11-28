# Receipt Auto Tracker

Turn one or more UTF-8 plain-text receipts into a CSV report. Requires Python
3.10 or newer.

Save a receipt as `receipt.txt`:

```text
Corner Shop
Date: 2026-11-28
Subtotal: 17.00
Total: INR 18.50
```

From the repository root, run:

```sh
python -m src.app receipt.txt
```

```csv
source,merchant,date,total,currency
receipt.txt,Corner Shop,2026-11-28,18.50,INR
```

Pass multiple paths for a combined report. The first nonblank line supplies the
merchant name. Dates are optional and use YYYY-MM-DD. Supported total labels are
`Total`, `Grand Total`, `Total Due`, and `Amount Due`. Amounts use a decimal point
and can include comma thousands separators. Currency codes can be USD, EUR, GBP,
or INR. A bare dollar sign is preserved as `$`.

The report goes to standard output. If any receipt fails, the CLI prints the
error to standard error and exits with status 1.

```sh
python -m unittest discover -s tests -v
```
