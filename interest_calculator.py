import streamlit as st

st.set_page_config(page_title="Interest Calculator", layout="centered")
st.title("💰 Interest Calculator")

# Create tabs for simple and compound interest
tab1, tab2 = st.tabs(["Simple Interest", "Compound Interest"])

with tab1:
    st.header("Simple Interest")
    st.write("Calculate: **A = P(1 + rt)**")
    
    col1, col2 = st.columns(2)
    with col1:
        principal_simple = st.number_input("Principal ($)", value=1000.0, min_value=0.0, key="principal_simple")
        rate_simple = st.number_input("Annual Rate (%)", value=5.0, min_value=0.0, key="rate_simple")
    with col2:
        time_simple = st.number_input("Time (Years)", value=1.0, min_value=0.0, key="time_simple")
    
    if st.button("Calculate Simple Interest"):
        rate_decimal = rate_simple / 100
        interest_earned = principal_simple * rate_decimal * time_simple
        total_amount = principal_simple + interest_earned
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Principal", f"${principal_simple:,.2f}")
        with col2:
            st.metric("Interest Earned", f"${interest_earned:,.2f}")
        with col3:
            st.metric("Total Amount", f"${total_amount:,.2f}")

with tab2:
    st.header("Compound Interest")
    st.write("Calculate: **A = P(1 + r/n)^(nt)**")
    
    col1, col2 = st.columns(2)
    with col1:
        principal_compound = st.number_input("Principal ($)", value=1000.0, min_value=0.0, key="principal_compound")
        rate_compound = st.number_input("Annual Rate (%)", value=5.0, min_value=0.0, key="rate_compound")
    with col2:
        time_compound = st.number_input("Time (Years)", value=1.0, min_value=0.0, key="time_compound")
    
    compounds_per_year = st.selectbox(
        "Compounding Frequency",
        {1: "Annually", 2: "Semi-annually", 4: "Quarterly", 12: "Monthly", 365: "Daily"}
    )
    
    if st.button("Calculate Compound Interest"):
        rate_decimal = rate_compound / 100
        total_amount = principal_compound * (1 + rate_decimal / compounds_per_year) ** (compounds_per_year * time_compound)
        interest_earned = total_amount - principal_compound
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Principal", f"${principal_compound:,.2f}")
        with col2:
            st.metric("Interest Earned", f"${interest_earned:,.2f}")
        with col3:
            st.metric("Total Amount", f"${total_amount:,.2f}")

st.divider()
st.caption("💡 Tip: Compare simple vs compound interest by entering the same values in both tabs!")
