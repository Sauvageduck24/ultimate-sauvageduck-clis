# Tenders Agent CLI

`tenders-agent opportunities.csv --keyword software --json` screens local CSV rows with `tender_id,title,deadline,estimated_value_eur,keywords,eligibility_confirmed`. It excludes expired items by default, then sorts by keyword match and deadline. Verify the contracting authority records and eligibility manually. No tenders are fetched or submitted.
