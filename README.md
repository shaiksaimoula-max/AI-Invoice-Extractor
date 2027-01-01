
# AI Invoice Extractor

## Project Overview
AI Invoice Extractor is a Python-based invoice processing application
that extracts important information from PDF invoices.

It helps accounts teams identify missing information,
duplicate invoices and incorrect calculations.

## Features
- PDF invoice upload
- Text extraction using PyMuPDF
- OCR support for scanned PDFs
- Vendor name extraction
- Invoice number extraction
- Invoice date and due date extraction
- Invoice amount extraction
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

Install dependencies:

pip install -r requirements.txt

Install Tesseract OCR and Poppler on your system.

## Run Application

streamlit run app.py

## Project Testing
The application was tested using:
1. Normal PDF invoice
2. Scanned PDF invoice
3. Missing invoice number
4. Incorrect line item calculation
5. Duplicate invoice

See verification_log.md for test results.

## Documentation
- questions_assumptions.md
- verification_log.md

## Important Safety Note
This application does not automatically approve or pay invoices.
Final approval must always be completed by a human clerk.

## Current Limitations
The current version uses Python rules, regex and OCR.
It does not use an LLM-based AI model.
