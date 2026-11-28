import streamlit as st
from parser import extract_receipt_data, receipts_to_csv

st.set_page_config(page_title="Receipt Auto-Tracker", page_icon="🧾")
st.title("🧾 Receipt Auto-Tracker")
st.write("Paste raw receipt text below to extract structured expense data.")

if "receipts" not in st.session_state:
    st.session_state.receipts = []

raw_input = st.text_area(
    "Paste Receipt Text",
    height=180,
    placeholder="Coffee House\nDate: 2026-11-28\nLatte 250.00\nTotal: ₹250.00",
)

if st.button("Extract & Add Receipt"):
    if raw_input.strip():
        parsed = extract_receipt_data(raw_input)
        st.session_state.receipts.append(parsed)
        st.success(f"Added: {parsed.vendor} | {parsed.date} | {parsed.total}")
    else:
        st.warning("Please paste some receipt text first.")

if st.session_state.receipts:
    st.subheader("Extracted Expenses")
    st.table([vars(r) for r in st.session_state.receipts])

    csv_data = receipts_to_csv(st.session_state.receipts)
    st.download_button(
        label="Download CSV",
        data=csv_data,
        file_name="expenses.csv",
        mime="text/csv",
    )
