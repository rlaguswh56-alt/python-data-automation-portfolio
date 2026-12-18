# Python Data Automation Portfolio

Four runnable Python demos for cleaning exports, checking records before import, comparing payment exports, and summarizing sales. The examples use fictional data and are not past client engagements.

| Demo | Business problem | Output |
| --- | --- | --- |
| [Contact CSV cleanup](contact_csv_cleanup.py) | Contact exports with inconsistent headers, spacing, invalid emails, and duplicates | Clean CSV, flagged records, and JSON counts |
| [Product import check](product_import_check.py) | Stock and price files with bad values or duplicate SKUs | Import-ready CSV and issue list |
| [Invoice–payment match](invoice_payment_match.py) | Finding unpaid, partial, and unmatched records across two exports | Reconciliation CSV |
| [Weekly sales summary](weekly_sales_summary.py) | Repeating the same sales summary every week | Weekly sales by reporting week and channel |

## Try contact cleanup

Download the repository, open the folder, and run it with Python 3.10 or newer:

```bash
python contact_csv_cleanup.py contact-input.csv out
```

Compare the [fictional input](contact-input.csv) with the [cleaned output](contact-cleaned.csv), [issues for review](contact-issues.csv), and [processing summary](contact-cleanup-summary.json). The script accepts the three documented contact fields, keeps the earliest valid record per normalized email, and leaves the original untouched. Client-specific fields, duplicate rules, or spreadsheet integrations require a separate review.

The [full demo bundle](demo-source-and-tests.zip) contains all four case folders with step-by-step instructions, fictional inputs, expected outputs, and nine automated CLI tests. Each demo runs with Python alone and no third-party packages.
