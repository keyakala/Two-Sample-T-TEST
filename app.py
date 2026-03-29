import streamlit as st
import numpy as np
from statistics import stdev
from scipy.stats import t

# -------------------------------
# YOUR FUNCTION (UNCHANGED)
# -------------------------------
def two_test(a,b,alternative):
  n1=len(a)
  n2=len(b)
  x1=np.mean(a)
  x2=np.mean(b)
  s1=stdev(a)
  s2=stdev(b)
  alpha=0.05
  dof=n1=n2-2

  se=np.sqrt((s1**2/n1)+(s2**2)/n2)
  tcal=(x1-x2)/se
  if(alternative=="greater"):
    ppos=t.ppf(1-alpha,dof)
    if(tcal>ppos):
      return "Reject"
    else:
      return "Accept"
  if(alternative=="lesser"):
    pneg=t.ppf(alpha,dof)
    if(tcal<pneg):
      return "Reject"
    else:
      return "Accept"
  if(alternative=="two"):
    ppos=t.ppf(1-alpha/2,dof)
    pneg=t.ppf(alpha/2,dof)
    if(tcal>ppos or tcal<pneg):
      return "Reject"
    else:
      return "Accept"


# -------------------------------
# UI DESIGN
# -------------------------------
st.set_page_config(page_title="Two Sample T-Test", layout="centered")

st.title("📊 Two Sample T-Test")
st.write("Compare two samples using hypothesis testing")

st.markdown("---")

# Input columns
col1, col2 = st.columns(2)

with col1:
    st.subheader("Sample A")
    a_input = st.text_area("Enter values (comma-separated)", "10,12,14,15,13")

with col2:
    st.subheader("Sample B")
    b_input = st.text_area("Enter values (comma-separated)", "8,9,11,10,12")

# Alternative hypothesis
st.subheader("Hypothesis Type")
alternative = st.selectbox(
    "Choose alternative hypothesis",
    ["two", "greater", "lesser"]
)

st.markdown("---")

# Button
if st.button("Run Test 🚀"):
    try:
        # Convert input
        a = list(map(float, a_input.split(",")))
        b = list(map(float, b_input.split(",")))

        # Run test
        result = two_test(a, b, alternative)

        # Display Results
        st.subheader("📈 Result")

        st.write(f"**Sample A Mean:** {np.mean(a):.2f}")
        st.write(f"**Sample B Mean:** {np.mean(b):.2f}")

        if result == "Reject":
            st.error("❌ Reject Null Hypothesis")
        else:
            st.success("✅ Accept Null Hypothesis")

    except:
        st.warning("⚠️ Please enter valid numeric values separated by commas")