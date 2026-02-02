import streamlit as st

# Page config
st.set_page_config(
    page_title="WAFinity | AI Web Application Firewall",
    page_icon="🛡️",
    layout="centered"
)

# Title
st.title("🛡️ WAFinity – AI Powered Web Application Firewall")
st.markdown("A demo Web Application Firewall to detect malicious inputs")

st.divider()

# Input box
user_input = st.text_area(
    "🔍 Enter request / payload to analyze",
    placeholder="Example: <script>alert(1)</script> or ' OR 1=1 --",
    height=120
)

# Simple rule-based detection (demo logic)
def waf_detect(payload: str):
    payload = payload.lower()

    attack_patterns = [
        "<script>",
        "script>",
        "or 1=1",
        "' or '1'='1",
        "--",
        "union select",
        "drop table",
        "alert(",
        "../",
        "%3cscript%3e"
    ]

    for pattern in attack_patterns:
        if pattern in payload:
            return True, pattern

    return False, None


# Button
if st.button("🧪 Analyze Request"):
    if user_input.strip() == "":
        st.warning("⚠️ Please enter some input to analyze.")
    else:
        is_malicious, matched_pattern = waf_detect(user_input)

        if is_malicious:
            st.error("🚫 MALICIOUS REQUEST DETECTED")
            st.markdown(f"**Detected Pattern:** `{matched_pattern}`")
            st.markdown("🛑 Request would be **BLOCKED by WAF**")
        else:
            st.success("✅ Request is SAFE")
            st.markdown("✔ No malicious patterns detected")

st.divider()

# Footer
st.caption("Built by a Cybersecurity Learner | Python • ML • WAF")