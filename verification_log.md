# AI Invoice Extractor - Verification Log

## Test 1: Normal PDF Invoice
- Vendor: ABC OFFICE SUPPLIES
- Invoice Number: INV-1025
- Line items extracted successfully.
- Calculation checks passed.
- Result: PASSED

## Test 2: Scanned PDF Invoice
- OCR extraction used.
- Vendor and invoice details extracted.
- Line items extracted successfully.
- Calculation checks passed.
- Result: PASSED

## Test 3: Missing Invoice Number
- Vendor extracted successfully.
- Invoice Number: None
- Human review triggered.
- Result: PASSED

## Test 4: Wrong Line Item Calculation
- Quantity: 10
- Unit Price: Rs. 2000
- Expected Line Total: Rs. 20000
- Invoice Line Total: Rs. 15000
- Line-item mismatch detected.
- Previous limitation: Aggregate checks showed PASSED.
- Code updated to display a clear HUMAN REVIEW REQUIRED warning.
- Actual PDF retest: PENDING.

## Test 5: Duplicate Invoice
- Vendor: ABC OFFICE SUPPLIES
- Invoice Number: INV-1025
- Duplicate warning displayed.
- Result: PASSED

## Safety Note
The application does not automatically approve or pay invoices.
Final approval must always be completed by a human clerk.

## Known Testing Limitation
Test 4 requires another end-to-end test using an intentionally incorrect sample invoice.


## Live Deployment Test: INV-1025
- Tested on the deployed Streamlit application.
- Vendor Name: ABC OFFICE SUPPLIES
- Invoice Number: INV-1025
- Invoice Date: 01-Jan-2027
- Due Date: 15-Jan-2027
- Subtotal: Rs. 25,000
- GST: Rs. 4,500
- Invoice Total: Rs. 29,500
- All three line-item calculations: CORRECT.
- Subtotal Verification: PASSED.
- Invoice Total Verification: PASSED.
- Required Information Check: PASSED.
- Human approval requirement displayed.
- Result: PASSED
