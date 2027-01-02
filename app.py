
import streamlit as st
import fitz
import re
import pandas as pd
import sqlite3
import pytesseract
from pdf2image import convert_from_bytes

st.set_page_config(
    page_title="AI Invoice Extractor",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Invoice Extractor")
st.write("Upload an invoice PDF to extract and verify its details.")

uploaded_file = st.file_uploader(
    "Upload Invoice PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    pdf_bytes = uploaded_file.read()

    pdf = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    invoice_text = ""
    used_ocr = False

    for page in pdf:
        page_text = page.get_text().strip()

        if page_text:
            invoice_text += page_text + "\n"
        else:
            images = convert_from_bytes(
                pdf_bytes,
                dpi=300,
                first_page=page.number + 1,
                last_page=page.number + 1
            )

            page_text = pytesseract.image_to_string(
                images[0],
                config="--psm 6"
            )

            invoice_text += page_text + "\n"
            used_ocr = True

    st.success("PDF uploaded successfully!")

    with st.expander("Debug: Extracted PDF Text"):
        st.text(invoice_text)

    if used_ocr:
        st.info("Scanned PDF detected. OCR extraction used.")

    # Flexible Vendor Extraction
    lines_for_vendor = [
        line.strip()
        for line in invoice_text.splitlines()
        if line.strip()
    ]

    vendor = None

    ignored_headings = (
        "sample tax invoice", "tax invoice", "invoice", "bill to", "ship to",
        "vendor:", "supplier:", "invoice no",
        "invoice number", "date:", "gstin:",
        "phone:", "email:", "address:"
    )

    for candidate in lines_for_vendor[:20]:
        lower_candidate = candidate.lower()

        if lower_candidate.startswith(ignored_headings):
            continue

        if (
            re.search(r"[A-Za-z]", candidate)
            and not re.search(r"@", candidate)
            and not re.search(r"\d{5,}", candidate)
        ):
            vendor = candidate
            break

    # Flexible Invoice Number Extraction
    invoice_match = re.search(
        r"(?im)^\s*(?:invoice\s*(?:no\.?|number|#)|bill\s*(?:no\.?|number|#))\s*[:#-]?\s*([A-Z0-9][A-Z0-9/-]*)",
        invoice_text
    )

    invoice_number = (
        invoice_match.group(1) if invoice_match else None
    )
    # Duplicate Invoice Database

    conn = sqlite3.connect("invoice_database.db")
    
    cursor = conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS invoices (
        vendor TEXT,
        invoice_number TEXT,
        UNIQUE(vendor, invoice_number)
    )
    """)
    
    conn.commit()
    
    st.subheader("Duplicate Invoice Detection")
    
    if vendor and invoice_number:
    
        if st.button("Check and Record Invoice"):
    
            try:
                cursor.execute(
                    "INSERT INTO invoices VALUES (?, ?)",
                    (vendor.strip().lower(),
                     invoice_number.strip().lower())
                )
    
                conn.commit()
    
                st.success("New Invoice - Not a Duplicate!")
    
            except sqlite3.IntegrityError:
    
                st.error("WARNING: Duplicate Invoice Detected!")
    
    else:
        st.warning("Vendor or Invoice Number missing. Human review required.")
    
    conn.close()

    # Flexible Date Extraction
    date_pattern = (
        r"\b(?:\d{1,2}[-/ ](?:[A-Za-z]{3,9}|\d{1,2})[-/ ]\d{2,4}"
        r"|\d{4}-\d{2}-\d{2})\b"
    )

    def extract_date(label):
        match = re.search(
            r"(?im)^\s*" + label +
            r"\s*[:#-]?\s*(" + date_pattern + r")",
            invoice_text
        )
        return match.group(1).strip() if match else None

    invoice_date = extract_date(r"Invoice\s*Date")
    due_date = extract_date(r"Due\s*Date")

    # Flexible Amount Extraction
    def extract_amount(label):
        pattern = (
            r"(?im)^\s*" + label +
            r"\s*[:#-]?\s*(?:Rs\.?|₹|INR)?\s*"
            r"([\d,]+(?:\.\d{1,2})?)"
        )

        match = re.search(pattern, invoice_text)

        if match:
            return float(match.group(1).replace(",", ""))

        return None

    subtotal = extract_amount(r"Subtotal")
    cgst = extract_amount(r"CGST\s*\(.*?\)")
    sgst = extract_amount(r"SGST\s*\(.*?\)")
    igst = extract_amount(r"IGST\s*\(.*?\)")

    gst = sum(value or 0 for value in [cgst, sgst, igst])

    if cgst is None and sgst is None and igst is None:
        gst = extract_amount(r"GST\s*(?:\([^)]*\))?")

    # Fallback: detect GST amount when label and value
    # appear on separate lines in extracted PDF text.
    if gst is None:
        gst_match = re.search(
            r"(?im)^\s*GST\s*\n\s*(?:Rs\.?|₹|INR)?\s*"
            r"([\d,]+(?:\.\d{1,2})?)",
            invoice_text
        )
        if gst_match:
            gst = float(gst_match.group(1).replace(",", ""))

    total = extract_amount(r"Invoice\s*Total")

    st.subheader("Extracted Invoice Details")

    st.write("Vendor Name:", vendor)
    st.write("Invoice Number:", invoice_number)
    st.write("Invoice Date:", invoice_date)
    st.write("Due Date:", due_date)

    st.subheader("Invoice Amounts")

    col1, col2, col3 = st.columns(3)

    col1.metric("Subtotal", f"₹{subtotal:,.2f}" if subtotal is not None else "Not found")
    col2.metric("GST", f"₹{gst:,.2f}" if gst is not None else "Not found")
    col3.metric("Invoice Total", f"₹{total:,.2f}" if total is not None else "Not found")

    # Line Items Extraction - Normal PDF and Scanned PDF

    lines = [
        line.strip()
        for line in invoice_text.splitlines()
        if line.strip()
    ]

    line_items = []

    def is_number(value):
        try:
            float(value.replace(",", ""))
            return True
        except ValueError:
            return False

    # Find the beginning of line items
    if "Line Total (INR)" in lines:
        start_index = lines.index("Line Total (INR)") + 1
    elif "Line Total" in lines:
        start_index = lines.index("Line Total") + 1
    else:
        start_index = 0


    # Support labeled invoice fields
    for i, line in enumerate(lines):

        match = re.match(r"(?i)^\s*Description\s*:\s*(.+)$", line)

        if match:
            description = match.group(1).strip()
            values = {}

            for candidate in lines[i+1:i+5]:
                field = re.match(
                    r"(?i)^\s*(Quantity|Unit Price|Line Total)\s*:\s*([\d,]+(?:\.\d+)?)",
                    candidate
                )

                if field:
                    values[field.group(1).lower()] = float(
                        field.group(2).replace(",", "")
                    )

            if all(key in values for key in ["quantity", "unit price", "line total"]):
                line_items.append({
                    "Product Name": description,
                    "Quantity": int(values["quantity"]),
                    "Unit Price": values["unit price"],
                    "Line Total": values["line total"]
                })

    # Fallback for table-style invoices
    if not line_items:
        for i in range(start_index, len(lines) - 3):
            description = lines[i]

            if description.lower().startswith(
                ("subtotal", "gst", "invoice total", "due date",
                 "invoice date", "invoice no", "vendor", "bill to")
            ):
                continue

            if (
                is_number(lines[i + 1])
                and is_number(lines[i + 2])
                and is_number(lines[i + 3])
            ):
                line_items.append({
                    "Product Name": description,
                    "Quantity": int(float(lines[i + 1].replace(",", ""))),
                    "Unit Price": float(lines[i + 2].replace(",", "")),
                    "Line Total": float(lines[i + 3].replace(",", ""))
                })

    if not line_items:
        st.warning("Could not extract line items.")
    st.subheader("Invoice Line Items")

    if line_items:
        df = pd.DataFrame(line_items)
        st.dataframe(df, use_container_width=True)

        # Calculation Verification
        st.subheader("Calculation Verification")

        calculated_subtotal = 0
        line_checks = []

        for item in line_items:
            expected_line_total = (
                item["Quantity"] * item["Unit Price"]
            )

            is_correct = abs(
                expected_line_total - item["Line Total"]
            ) < 0.01

            line_checks.append(is_correct)
            calculated_subtotal += item["Line Total"]

            if is_correct:
                st.success(
                    f'{item["Product Name"]}: Line Total CORRECT'
                )
            else:
                st.error(
                    f'{item["Product Name"]}: Line Total MISMATCH'
                )

        subtotal_correct = (
            subtotal is not None
            and abs(calculated_subtotal - subtotal) < 0.01
        )

        total_correct = (
            subtotal is not None
            and gst is not None
            and total is not None
            and abs((subtotal + gst) - total) < 0.01
        )

        st.write("Calculated Line Items Subtotal:",
                 f"₹{calculated_subtotal:,.2f}")

        if subtotal_correct:
            st.success("Subtotal Verification: PASSED")
        else:
            st.error("Subtotal Verification: FAILED")

        if total_correct:
            st.success("Invoice Total Verification: PASSED")
        else:
            st.error("Invoice Total Verification: FAILED")

        if all(line_checks) and subtotal_correct and total_correct:
            st.success("All Calculation Checks PASSED!")
        else:
            st.warning("NEEDS HUMAN REVIEW")

    else:
        st.warning("Line items unavailable. Human review required.")

    # Step 20: Missing Information Detection
    missing_fields = []

    if not vendor:
        missing_fields.append("Vendor Name")

    if not invoice_number:
        missing_fields.append("Invoice Number")

    if missing_fields:
        st.error("NEEDS HUMAN REVIEW")
        st.write("Missing Information:")

        for field in missing_fields:
            st.write("-", field)
    else:
        st.success("Required Information Check: PASSED")

    st.info("Final approval must be done by a human clerk.")
