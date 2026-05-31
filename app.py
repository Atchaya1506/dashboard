import streamlit as st

st.set_page_config(
    page_title="Online Education Analysis",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Online Education Platform Analysis")
st.markdown("### Coursera | Udemy | edX")
st.divider()

col1, col2, col3 = st.columns(3)
with col1:
    st.info("📊 **Page 1** — Overview\n\nAll platforms combined analysis")
with col2:
    st.success("🎓 **Page 2** — Coursera\n\nDetailed Coursera analysis")
with col3:
    st.warning("💰 **Page 3** — Udemy\n\nDetailed Udemy analysis")

col1, col2 = st.columns(2)
with col1:
    st.error("🏛️ **Page 4** — edX\n\nDetailed edX analysis")
with col2:
    st.info("👈 Left sidebar-ல் pages select பண்ணு!")

st.divider()
st.markdown("""
### 📌 Project Info
- **Dataset**: Coursera + Udemy + edX
- **Total Courses**: 5,417
- **Analysis**: Enrollment, Rating, Price, Institution
""")