import csv
import io
import re
from dataclasses import dataclass, asdict
from typing import List, Optional


@dataclass
class ReceiptData:
    vendor: str
    date: str
    total: float


def extract_receipt_data(raw_text: str) -> ReceiptData:
    """Extracts vendor, date, and total amount from raw receipt text."""
    lines = [line.strip() for line in raw_text.splitlines() if line.strip()]
    vendor = lines[0] if lines else "Unknown Vendor"

    # Match common date formats (YYYY-MM-DD, DD/MM/YYYY, MM-DD-YYYY)
    date_match = re.search(
        r"\b(\d{4}-\d{2}-\d{2}|\d{2}[/-]\d{2}[/-]\d{4})\b", raw_text
    )
    date_str = date_match.group(1) if date_match else "Unknown Date"

    # Match total amount (looks for 'Total' followed by optional currency and digits)
    total_match = re.search(
        r"(?i)total\s*[:\-]?\s*(?:₹|\$|INR|USD)?\s*(\d+(?:,\d{3})*(?:\.\d{1,2})?)",
        raw_text,
    )
    if total_match:
        clean_amount = total_match.group(1).replace(",", "")
        total_val = float(clean_amount)
    else:
        total_val = 0.0

    return ReceiptData(vendor=vendor, date=date_str, total=total_val)


def receipts_to_csv(receipts: List[ReceiptData]) -> str:
    """Converts a list of ReceiptData objects into a CSV string."""
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=["vendor", "date", "total"])
    writer.writeheader()
    for item in receipts:
        writer.writerow(asdict(item))
    return output.getvalue()
