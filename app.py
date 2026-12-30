import streamlit as st
import pickle
import numpy as np
import pandas as pd

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="Smart Shopping Assistant",
    page_icon="🛍️",
    layout="centered"
)

# ---------------- LOAD MODEL ----------------
import os

@st.cache_resource
def load_models():
    if not os.path.exists("model.pkl"):
        import model
        model.train_model()
    with open("model.pkl", "rb") as f:
        return pickle.load(f)

model_s = load_models()

# ---------------- CSS ----------------
st.markdown("""
<style>
.stApp {
    background: #0B1120;
    color: white;
}

.block-container {
    max-width: 750px;
    padding-top: 3rem;
}

.hero {
    text-align: center;
    padding: 25px 10px;
}

.hero h1 {
    font-size: 34px;
    font-weight: 800;
}

.hero p {
    color: #94A3B8;
    font-size: 15px;
}

.card {
    background: #162238;
    border: 1px solid #2A3954;
    border-radius: 16px;
    padding: 22px;
    margin: 15px 0;
}

.result {
    background: #172B40;
    border: 1px solid #345276;
    border-radius: 16px;
    padding: 25px;
    margin-top: 20px;
}

.stButton button {
    background: linear-gradient(90deg, #7657FF, #477BFF);
    color: white;
    border: none;
    border-radius: 10px;
    height: 50px;
    font-weight: 700;
    font-size: 16px;
}

div[data-baseweb="input"] > div {
    background: #162238;
}

label {
    color: #DCE5F5 !important;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------
st.markdown("""
<div class="hero">
    <div style="font-size:35px;">🛍️</div>
    <h1>Smart Shopping Assistant</h1>
    <p>Think before you spend. Make smarter buying decisions.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- INPUTS ----------------
st.markdown("### Let's check your purchase")

st.caption("Enter a few details to see whether this purchase fits your budget.")

with st.container(border=True):

    st.markdown("#### 1. Product details")

    price = st.number_input(
        "How much does the product cost? (₹)",
        min_value=100,
        value=5000,
        step=500
    )

    usage = st.number_input(
        "How many times will you use it per month?",
        min_value=1,
        max_value=30,
        value=10
    )

with st.container(border=True):

    st.markdown("#### 2. Your monthly finances")

    salary = st.number_input(
        "Your monthly income (₹)",
        min_value=5000,
        value=50000,
        step=1000
    )

    expenses = st.number_input(
        "Your monthly expenses (₹)",
        min_value=0,
        value=30000,
        step=1000
    )

st.markdown("")

analyze = st.button(
    "Check My Purchase →",
    use_container_width=True
)


# ---------------- RESULTS ----------------
if analyze:

    if expenses >= salary:
        st.error(
            "Your expenses are equal to or higher than your income. "
            "Please check your financial details before proceeding."
        )

    else:

        # Keep model feature order unchanged
        free_income = salary - expenses

        input_data = pd.DataFrame(
            [[price, salary, expenses, usage, 0.5]],
            columns=[
                "price",
                "salary",
                "expenses",
                "usage",
                "need_score"
            ]
        )

        safety = float(model_s.predict(input_data)[0])
        safety = float(np.clip(safety, 0, 1))

        cost_per_use = price / usage
        monthly_savings = free_income

        st.markdown("---")
        st.markdown("### Your Purchase Result")

        if safety >= 0.60:

            st.markdown("""
            <div class="result">
                <div style="font-size:35px;">🟢</div>
                <h2 style="color:#4ADE80;">You can consider buying!</h2>
                <p style="color:#CBD5E1;">
                    Your purchase appears affordable based on
                    the information you provided.
                </p>
            </div>
            """, unsafe_allow_html=True)

        elif safety >= 0.35:

            st.markdown("""
            <div class="result">
                <div style="font-size:35px;">🟡</div>
                <h2 style="color:#FBBF24;">Think before buying</h2>
                <p style="color:#CBD5E1;">
                    This purchase may put pressure on your
                    monthly budget. Consider saving first.
                </p>
            </div>
            """, unsafe_allow_html=True)

        else:

            st.markdown("""
            <div class="result">
                <div style="font-size:35px;">🔴</div>
                <h2 style="color:#F87171;">Better to wait</h2>
                <p style="color:#CBD5E1;">
                    This purchase may be difficult to manage
                    with your current monthly budget.
                </p>
            </div>
            """, unsafe_allow_html=True)

        # Simple metrics only
        st.markdown("#### Your spending breakdown")

        c1, c2 = st.columns(2)

        c1.metric(
            "Cost per use",
            f"₹{cost_per_use:,.0f}"
        )

        c2.metric(
            "Money left monthly",
            f"₹{monthly_savings:,.0f}"
        )

