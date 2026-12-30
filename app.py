import json
from pathlib import Path
import streamlit as st
from vault import Vault

HERE = Path(__file__).parent
STORE = HERE / "vault.state.json"
if not STORE.exists():
    STORE.write_text((HERE / "fixtures" / "memories.json").read_text())
vault = Vault(STORE)

st.set_page_config(page_title="My Memory Vault")
st.title("My Memory Vault")
with st.sidebar.form("add", clear_on_submit=True):
    text = st.text_input("Remember this")
    expires = st.date_input("Forget after (optional)", value=None)
    if st.form_submit_button("Add") and text:
        vault.add(text, "me", expires.isoformat() if expires else None)
for item in vault.items:
    left, right = st.columns([5, 1])
    left.markdown(f"**{item['text']}**  \nfrom {item['source']} · expires {item['expires'] or 'never'}")
    if right.button("Delete", key=item["id"]):
        vault.delete(item["id"])
        st.rerun()
st.subheader("What an AI would see today")
st.code("\n".join(vault.context()) or "(nothing)", language=None)
st.download_button("Export everything", json.dumps(vault.items, indent=1), "memories.json")
