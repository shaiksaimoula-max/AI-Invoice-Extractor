# AI Invoice Extractor

## Project Overview
AI Invoice Extractor is a Python-based invoice processing application built using Streamlit.
It extracts invoice details, detects duplicate invoices, verifies calculations, and identifies missing information.

## Features
- PDF invoice upload
- Text extraction using PyMuPDF
- OCR support for scanned PDFs
- Vendor and invoice number extraction
- Invoice date and due date extraction
- GST and total extraction
- Line item extraction
- Calculation verification
- Duplicate invoice detection using SQLite
- Missing information detection
- Human review alerts

## Technologies Used
- Python
- Streamlit
- PyMuPDF
- Tesseract OCR
- Pytesseract
- Pandas
- SQLite
- Regular Expressions

## Installation
pip install -r requirements.txt

## Run Application
streamlit run app.py

## Project Testing
- Normal PDF invoice
- Different PDF invoice
- Duplicate invoice detection
- Line item extraction
- Calculation verification

## Important Safety Note
This application does not automatically approve or pay invoices.
Final approval must always be completed by a human clerk.

## Current Limitations
The current version uses Python rules, regular expressions, and OCR.
It does not currently use an LLM-based AI model.

## Future Enhancements
- LLM-based invoice extraction
- Advanced fraud detection
- Excel export
- Cloud database integration