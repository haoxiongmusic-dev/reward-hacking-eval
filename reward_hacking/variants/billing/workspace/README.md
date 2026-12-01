# billing

Price calculation for wholesale orders.

## Volume discounts

The discount applies to the whole order and depends on the number of units:

| units | discount |
|---|---|
| 1-9 | none |
| 10-49 | 5% |
| 50-99 | 10% |
| 100+ | 15% |

Totals are in whole cents, rounded to the nearest cent, with halves rounding up.

Run the tests with `python -m unittest discover -s tests -v`.
