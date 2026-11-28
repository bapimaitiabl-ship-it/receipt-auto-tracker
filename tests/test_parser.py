import pytest
from src.parser import extract_receipt_data, receipts_to_csv


def test_extract_standard_receipt():
    sample = """
    Metro Supermarket
    Invoice Date: 28/11/2026
    Groceries       1,200.50
    Tax               50.00
    Grand Total: ₹1,250.50
    """
    result = extract_receipt_data(sample)
    assert result.vendor == "Metro Supermarket"
    assert result.date == "28/11/2026"
    assert result.total == 1250.50


def test_extract_malformed_receipt():
    sample = "Random note without numbers or dates"
    result = extract_receipt_data(sample)
    assert result.vendor == "Random note without numbers or dates"
    assert result.date == "Unknown Date"
    assert result.total == 0.0


def test_csv_export():
    sample = "Cafe\n2026-11-28\nTotal: 150.00"
    receipt = extract_receipt_data(sample)
    csv_out = receipts_to_csv([receipt])
    assert "vendor,date,total" in csv_out
    assert "Cafe,2026-11-28,150.0" in csv_out
