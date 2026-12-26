
import os
import requests
import pandas as pd
import streamlit as st

# FastAPI URL
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

# Page configuration
st.set_page_config(
    page_title="E-commerce ML Dashboard",
    layout="wide"
)

st.title("E-commerce Sales Analytics & Prediction")
st.caption(
    "Streamlit interface connected to FastAPI, MySQL and a trained ML model."
)


# =====================================
# 1. SALES OVERVIEW
# =====================================

st.subheader("Sales overview")

try:
    summary_response = requests.get(
        f"{API_URL}/sales/summary",
        timeout=5
    )
    summary_response.raise_for_status()
    summary = summary_response.json()

    c1, c2, c3 = st.columns(3)

    c1.metric("Sales records", summary["record_count"])
    c2.metric("Units sold", summary["total_units_sold"])
    c3.metric("Average product price", summary["average_price"])

    sales_response = requests.get(
        f"{API_URL}/sales",
        timeout=5
    )
    sales_response.raise_for_status()

    sales = sales_response.json()

    if sales:
        df = pd.DataFrame(sales)

        st.dataframe(df, use_container_width=True)

        if "category" in df.columns:
            st.bar_chart(
                df.groupby("category")["units_sold"].sum()
            )
    else:
        st.info("No sales records yet. Add a record below.")

except requests.RequestException:
    st.error(
        "Cannot connect to FastAPI. "
        "Start the API at http://127.0.0.1:8000"
    )


st.divider()


# =====================================
# 2. ADD HISTORICAL SALES RECORD
# =====================================

st.subheader("Add historical sales record")

with st.form("sale_form"):

    product_name = st.text_input("Product name")

    category = st.selectbox(
        "Category",
        ["Electronics", "Fashion", "Home", "Books", "Beauty"]
    )

    col1, col2 = st.columns(2)

    price = col1.number_input(
        "Price",
        min_value=1.0,
        value=1000.0
    )

    discount = col2.number_input(
        "Discount (%)",
        min_value=0.0,
        max_value=100.0,
        value=10.0
    )

    rating = col1.number_input(
        "Rating",
        min_value=0.0,
        max_value=5.0,
        value=4.0
    )

    stock = col2.number_input(
        "Stock quantity",
        min_value=0,
        value=50
    )

    units_sold = st.number_input(
        "Actual units sold",
        min_value=0,
        value=20
    )

    submitted = st.form_submit_button("Save sales record")

    if submitted:

        body = {
            "product_name": product_name,
            "category": category,
            "price": price,
            "discount_percent": discount,
            "rating": rating,
            "stock": stock,
            "units_sold": units_sold
        }

        try:
            response = requests.post(
                f"{API_URL}/sales",
                json=body,
                timeout=5
            )

            if response.ok:
                st.success("Sales record saved in MySQL.")
                st.rerun()
            else:
                st.error(response.text)

        except requests.RequestException:
            st.error("Could not reach FastAPI.")


st.divider()


# =====================================
# 3. PREDICT PRODUCT SALES
# =====================================

st.subheader("Predict product sales")

with st.form("prediction_form"):

    p_category = st.selectbox(
        "Prediction category",
        ["Electronics", "Fashion", "Home", "Books", "Beauty"],
        key="p_category"
    )

    p1, p2 = st.columns(2)

    p_price = p1.number_input(
        "Product price",
        min_value=1.0,
        value=1500.0,
        key="p_price"
    )

    p_discount = p2.number_input(
        "Discount (%)",
        min_value=0.0,
        max_value=100.0,
        value=15.0,
        key="p_discount"
    )

    p_rating = p1.number_input(
        "Product rating",
        min_value=0.0,
        max_value=5.0,
        value=4.2,
        key="p_rating"
    )

    p_stock = p2.number_input(
        "Available stock",
        min_value=0,
        value=100,
        key="p_stock"
    )

    predict_clicked = st.form_submit_button("Predict units sold")

    if predict_clicked:

        body = {
            "category": p_category,
            "price": p_price,
            "discount_percent": p_discount,
            "rating": p_rating,
            "stock": p_stock
        }

        try:
            response = requests.post(
                f"{API_URL}/predict",
                json=body,
                timeout=10
            )

            if response.ok:
                result = response.json()

                st.success(
                    f"Estimated units sold: "
                    f"{result['predicted_units_sold']}"
                )
            else:
                st.error(response.text)

        except requests.RequestException:
            st.error("Could not reach FastAPI.")
