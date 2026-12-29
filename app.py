import streamlit as st
import market_service as market
from ollama_client import ask

st.set_page_config(page_title="Market Manager AI", page_icon="🛒", layout="wide")
st.title("🛒 Market Manager AI")
st.caption("Stok, satış ve Ollama yönetim paneli")
market.seed()
items = market.products()
history = market.sales()
a, b, c = st.columns(3)
a.metric("Ürün sayısı", len(items))
b.metric("Toplam stok", sum(p["stock"] for p in items))
c.metric("Satış toplamı", f"{sum(s['total'] for s in history):.2f} ₺")
stock_tab, sale_tab, ai_tab = st.tabs(["Stok yönetimi", "Satışlar", "Ollama asistanı"])
with stock_tab:
    st.dataframe(items, use_container_width=True)
    with st.form("product"):
        name = st.text_input("Ürün adı")
        price = st.number_input("Fiyat (₺)", min_value=0.0, step=1.0)
        stock = st.number_input("Stok", min_value=0, step=1)
        if st.form_submit_button("Ürün ekle"):
            try:
                market.add_product(name, price, stock)
                st.rerun()
            except ValueError as exc:
                st.error(str(exc))
    st.subheader("Azalan stoklar")
    st.write([p["name"] for p in items if p["stock"] < 10] or "Azalan stok yok.")
with sale_tab:
    lookup = {p["name"]: p["id"] for p in items}
    with st.form("sale"):
        product = st.selectbox("Ürün", list(lookup))
        quantity = st.number_input("Adet", min_value=1, step=1)
        if st.form_submit_button("Satışı kaydet"):
            try:
                total = market.sell(lookup[product], quantity)
                st.success(f"Satış kaydedildi · {total:.2f} ₺")
            except ValueError as exc:
                st.error(str(exc))
    st.dataframe(history, use_container_width=True)
with ai_tab:
    model = st.text_input("Ollama modeli", "qwen2.5:3b")
    url = st.text_input("Ollama adresi", "http://127.0.0.1:11434")
    question = st.text_input("Market hakkında soru")
    if st.button("Sor") and question.strip():
        try:
            with st.spinner("Ollama yanıtlıyor…"):
                st.write(ask(question, {"products": items, "sales": history[:20]}, model, url))
        except RuntimeError as exc:
            st.error(str(exc))
