# AI Invoice Extractor - Verification Log

## Test 1: Normal PDF Invoice
- Vendor: ABC OFFICE SUPPLIES
- Invoice Number: INV-1025
- Result: PASSED
- Line items extracted successfully.
- Calculation checks passed.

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
- Result: MISMATCH detected.
- Subtotal and Invoice Total checks showed PASSED.
- Limitation: Aggregate checks did not independently flag
  the incorrect line item.

## Test 5: Duplicate Invoice
- Vendor: ABC OFFICE SUPPLIES
- Invoice Number: INV-1025
- Duplicate warning displayed.
- Result: PASSED

## Safety Note
The application does not automatically approve payments.
Final approval must be completed by a human clerk.
