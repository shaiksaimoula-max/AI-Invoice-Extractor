# Questions and Assumptions
## The Invoice That Almost Got Paid

## Questions I Would Ask the City Council

1. Which invoice formats and layouts are commonly received?
2. Should the system support multiple currencies?
3. Which tax types should be supported?
4. How should duplicate invoices be identified?
5. What information is mandatory before an invoice can be reviewed?
6. Should scanned handwritten invoices also be supported?
7. What is the council's required data retention period?
8. Should invoices with calculation mismatches be blocked from payment approval?
9. Which accounting or payment system should receive the extracted invoice data?

## Answers Received

No direct answers from the City Council were available during development. I proceeded using clearly stated assumptions.

## Questions I Would Still Ask

- How should credit notes and revised invoices be handled?
- Should duplicate detection include invoice amount and invoice date?
- What level of confidence is required before extracted information can be accepted?
- Who should be authorized to approve invoices?

## Project Assumptions

1. PDF is the primary invoice input format.
2. Vendor name and invoice number are important identification fields.
3. Invoice dates and amounts should be extracted automatically.
4. OCR is used when a PDF page has no extractable text.
5. Incorrect calculations must be flagged for human review.
6. Duplicate invoices are identified using vendor name and invoice number.
7. Missing mandatory information requires human review.
8. The application does not automatically approve or pay invoices.
9. Final approval is always performed by a human clerk.

## Known Limitations

1. Different invoice layouts may affect extraction accuracy.
2. OCR can make mistakes when scanned documents are unclear.
3. Handwritten invoices are not fully supported.
4. The current extraction uses Python rules, regular expressions, and OCR, not an LLM-based model.
5. Duplicate detection currently depends on vendor name and invoice number.
6. Human verification is required before payment approval.
