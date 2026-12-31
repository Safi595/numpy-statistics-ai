import re
import numpy as np
import streamlit as st

st.set_page_config(page_title="NumPy Statistics AI")
st.title("NumPy Statistics AI")

raw = st.text_area(
    "Numbers comma ya space se alag kar ke likhein:",
    value="12, 18, 25, 30, 35, 42, 50, 120",
    height=110,
)

tokens = re.findall(r"-?\d+(?:\.\d+)?", raw)
if not tokens:
    st.warning("Kam az kam ek number enter karein.")
else:
    arr = np.array(tuple(float(t) for t in tokens), dtype=float)
    q1, median, q3 = np.percentile(arr, (25, 50, 75))
    iqr = q3 - q1
    low_fence = q1 - 1.5 * iqr
    high_fence = q3 + 1.5 * iqr
    outliers = tuple(float(x) for x in arr if x < low_fence or x > high_fence)

    st.subheader("Core Statistics")
    st.write(f"**Count:** {arr.size}")
    st.write(f"**Mean:** {np.mean(arr):.2f}")
    st.write(f"**Median:** {median:.2f}")
    st.write(f"**Std Dev:** {np.std(arr):.2f}")
    st.write(f"**Variance:** {np.var(arr):.2f}")
    st.write(f"**Min / Max:** {np.min(arr):.2f} / {np.max(arr):.2f}")
    st.write(f"**Q1 / Q3 (IQR):** {q1:.2f} / {q3:.2f} ({iqr:.2f})")

    st.subheader("Outlier Detection (IQR)")
    if outliers:
        st.warning(f"Detected outliers: {outliers}")
    else:
        st.success("Koi outlier detect nahi hua.")

    st.subheader("Values Chart")
    st.bar_chart(arr)
