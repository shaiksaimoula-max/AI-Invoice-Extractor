# AI Invoice Extractor

## The Invoice That Almost Got Paid

### Project Overview
AI Invoice Extractor is a Python-based invoice processing web application built using Streamlit. It extracts important information from PDF invoices, verifies calculations, detects duplicate invoices, and flags missing or inconsistent information for human review.

### Live Application
[Open AI Invoice Extractor](https://ai-invoice-extractor-ae6cemeesbv7tcbtf5appdd.streamlit.app/)

### Features
- Upload PDF invoices
- Extract text using PyMuPDF
- OCR support for scanned PDFs
- Extract vendor name and invoice number
- Extract invoice date and due date
- Extract subtotal, GST, and invoice total
- Extract invoice line items
- Verify quantity × unit price calculations
- Detect duplicate invoices using SQLite
- Identify missing information
- Display human review alerts for potential errors

### Technologies Used
- Python
- Streamlit
- PyMuPDF
- Tesseract OCR
- Pytesseract
- Pandas
- SQLite
- Regular Expressions

### Installation and Setup

1. Clone the repository:

   `git clone https://github.com/shaiksaimoula-max/AI-Invoice-Extractor.git`

2. Open the project directory:

   `cd AI-Invoice-Extractor`

3. Install dependencies:

   `pip install -r requirements.txt`

4. Run the application:

   `streamlit run app.py`

**Note:** Tesseract OCR must also be installed and configured for scanned PDF processing.

### Project Documentation
- `questions_assumptions.md` – Questions, assumptions, and known limitations.
- `verification_log.md` – Test cases and verification results.

### Testing
The application was checked against:
- Normal PDF invoices
- Scanned PDF invoices
- Missing invoice numbers
- Duplicate invoices
- Line-item calculation mismatches

See `verification_log.md` for the detailed results. Some end-to-end retesting is still pending.

### AI Tool Usage
AI assistance was used during development for coding guidance, debugging, documentation improvement, and test-case preparation.

The current invoice extraction implementation uses Python rules, regular expressions, PyMuPDF, and OCR. It does not currently use an LLM-based extraction model.

### Safety
The application does not automatically approve or pay invoices. Any missing information, duplicate warning, or calculation mismatch must be reviewed by a human clerk before approval.

### Current Limitations
- Different invoice layouts may affect extraction accuracy.
- OCR may produce errors on unclear scanned documents.
- Handwritten invoices are not fully supported.
- Duplicate detection currently depends on vendor name and invoice number.
- The application requires human verification before payment approval.

### Future Enhancements
- LLM-based invoice extraction
- Advanced fraud detection
- Excel export
- Cloud database integration
- Improved extraction confidence scoring
