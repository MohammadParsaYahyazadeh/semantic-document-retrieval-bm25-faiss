# TODO: رابط گرافیکی برای جستجو و نمایش نتایج
import streamlit as st
import requests

st.set_page_config(page_title="جستجوی هوشمند اسناد", layout="centered")
st.title("🔍 سامانه بازیابی هوشمند اسناد فارسی")

query = st.text_input("پرسش خود را وارد کنید:")

if st.button("جستجو"):
    if not query:
        st.warning("لطفاً یک پرسش وارد کنید.")
    else:
        with st.spinner("در حال جستجو..."):
            try:
                res = requests.post("http://localhost:5000/search", json={"query": query})
                if res.status_code == 200:
                    results = res.json()
                    st.subheader("📌 نتایج FAISS (جستجوی معنایی):")
                    for r in results["faiss_results"]:
                        st.write(f"🟢 {r}")

                    st.subheader("📌 نتایج BM25 (جستجوی واژه‌ای):")
                    for r in results["bm25_results"]:
                        st.write(f"🔵 {r}")
                else:
                    st.error("خطا در پاسخ API.")
            except Exception as e:
                st.error(f"اتصال برقرار نشد: {e}")
