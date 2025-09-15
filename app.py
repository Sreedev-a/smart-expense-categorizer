from datetime import date
import io

import pandas as pd
import streamlit as st

from core import CATEGORY_RULES, categorize, parse_expense
from storage import add_expense, import_expenses, load_expenses

st.set_page_config(page_title="Ledgerly", page_icon="◒", layout="wide")
st.markdown("""<style>
.stApp{background:radial-gradient(circle at 90% 0,#18352f 0,#090d12 38%);color:#eefcf7}
.block-container{max-width:1180px;padding-top:3rem}[data-testid=stMetric]{background:#111b1aaa;border:1px solid #27443d;border-radius:18px;padding:16px}
.stButton>button{border-radius:12px;font-weight:700}.stTabs [data-baseweb=tab-list]{gap:18px}
</style>""", unsafe_allow_html=True)
st.title("Ledgerly")
st.caption("A local-first spending dashboard with explainable automatic categories.")

entry, history, imports = st.tabs(["Add expense", "Insights", "Import / export"])
with entry:
    text = st.text_input("Expense", placeholder="Uber 320")
    spent_on = st.date_input("Date", date.today())
    predicted = None
    try:
        parsed = parse_expense(text) if text else None
        predicted = categorize(parsed.description) if parsed else "Other"
    except ValueError:
        parsed = None
    categories = list(CATEGORY_RULES) + ["Other"]
    category = st.selectbox("Category", categories, index=categories.index(predicted or "Other"))
    if st.button("Save expense", type="primary"):
        try:
            parsed = parse_expense(text)
            add_expense(spent_on.isoformat(), parsed.description, parsed.amount, category)
            st.success(f"Saved {parsed.description} in {category}.")
        except ValueError as exc:
            st.error(str(exc))

frame = load_expenses()
with history:
    if frame.empty:
        st.info("No expenses yet. Add one or import a CSV to unlock insights.")
    else:
        frame["month"] = pd.to_datetime(frame["spent_on"]).dt.to_period("M").astype(str)
        month = st.selectbox("Month", sorted(frame["month"].unique(), reverse=True))
        visible = frame[frame["month"] == month]
        a, b, c = st.columns(3)
        a.metric("Monthly spend", f"₹{visible.amount.sum():,.2f}")
        b.metric("Transactions", len(visible))
        c.metric("Daily average", f"₹{visible.groupby('spent_on').amount.sum().mean():,.2f}")
        totals = visible.groupby("category", as_index=False).amount.sum().sort_values("amount", ascending=False)
        chart, table = st.columns([1, 1])
        chart.bar_chart(totals.set_index("category"))
        table.dataframe(visible.drop(columns="month"), hide_index=True, use_container_width=True)

with imports:
    uploaded = st.file_uploader("Import CSV", type="csv")
    if uploaded and st.button("Import rows"):
        try:
            st.success(f"Imported {import_expenses(pd.read_csv(uploaded))} expenses.")
            st.rerun()
        except (ValueError, pd.errors.ParserError) as exc:
            st.error(str(exc))
    export = frame.drop(columns=["id"], errors="ignore").to_csv(index=False).encode()
    st.download_button("Download expense history", export, "expenses.csv", "text/csv", disabled=frame.empty)
    template = io.StringIO("spent_on,description,amount,category\n2026-08-19,Coffee,180,Food\n")
    st.download_button("Download CSV template", template.getvalue(), "expense-template.csv", "text/csv")

