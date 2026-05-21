"""Streamlit UI for the Chemical Reaction Prediction backend.

Usage: `streamlit run backend/frontend/streamlit_app.py`
"""
import streamlit as st
import httpx
import json
from datetime import datetime

DEFAULT_API = "http://localhost:8000/api/v1"


def api_post(url: str, data: dict, token: str = None):
    headers = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        with httpx.Client(timeout=30.0) as client:
            r = client.post(url, json=data, headers=headers)
            r.raise_for_status()
            return r.json()
    except Exception as e:
        return {"error": str(e)}


def api_get(url: str, token: str = None):
    headers = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        with httpx.Client(timeout=30.0) as client:
            r = client.get(url, headers=headers)
            r.raise_for_status()
            return r.json()
    except Exception as e:
        return {"error": str(e)}


st.set_page_config(page_title="ChemBot UI", layout="wide")

if "token" not in st.session_state:
    st.session_state["token"] = None

st.title("Chemical Reaction Prediction — Demo UI")

api_base = st.text_input("API Base URL", value=DEFAULT_API)

with st.expander("Login"):
    with st.form("login_form"):
        email = st.text_input("Email", value="user@example.com")
        password = st.text_input("Password", type="password", value="password")
        submitted = st.form_submit_button("Login")
        if submitted:
            res = api_post(f"{api_base}/auth/login", {"email": email, "password": password})
            if res.get("access_token"):
                st.session_state["token"] = res["access_token"]
                st.success("Logged in")
            else:
                st.error(f"Login failed: {res}")

cols = st.columns(2)

with cols[0]:
    st.header("Predict Reaction")
    with st.form("predict_form"):
        smiles = st.text_area("Input SMILES", value="CC(=O)O.CCO", height=80)
        temperature = st.number_input("Temperature (C)", value=240)
        pressure = st.number_input("Pressure (atm)", value=1.0, format="%.2f")
        solvent = st.text_input("Solvent", value="ethanol")
        catalyst = st.text_input("Catalyst", value="H2SO4")
        time_minutes = st.number_input("Time (min)", value=120)
        use_rag = st.checkbox("Use RAG (ChromaDB)", value=True)
        predict_btn = st.form_submit_button("Predict")
        if predict_btn:
            payload = {
                "smiles": smiles,
                "conditions": {
                    "temperature": int(temperature),
                    "pressure": float(pressure),
                    "solvent": solvent,
                    "catalyst": catalyst or None,
                    "time": int(time_minutes),
                },
                "use_rag": bool(use_rag),
            }
            token = st.session_state.get("token")
            if not token:
                st.warning("You are not logged in — calling predict without auth may fail.")
            res = api_post(f"{api_base}/predict", payload, token)
            if res.get("error"):
                st.error(res["error"]) 
            else:
                st.success("Prediction received")
                st.metric(label="Predicted Yield", value=f"{res.get('predicted_yield', 0)}%")
                st.metric(label="Confidence", value=f"{res.get('confidence_score', 0):.2f}")
                st.write("**Predicted Product SMILES**")
                st.code(res.get("predicted_product_smiles", ""))
                with st.expander("Mechanism / Explanation"):
                    st.write(res.get("mechanism", ""))
                with st.expander("Safety"):
                    st.json(res.get("safety", {}))
                with st.expander("RAG Context"):
                    st.write(res.get("rag_context", ""))
                with st.expander("Raw Response"):
                    st.json(res)

with cols[1]:
    st.header("History & Utilities")
    if st.button("Fetch My History"):
        token = st.session_state.get("token")
        if not token:
            st.warning("Please login first")
        else:
            hist = api_get(f"{api_base}/history", token)
            if hist.get("error"):
                st.error(hist["error"])
            else:
                st.write(f"Found {len(hist)} items")
                for item in hist:
                    created = item.get("created_at")
                    st.write(f"- [{created}] {item.get('input_smiles')} → {item.get('predicted_smiles')} ({item.get('status')})")

    st.subheader("Upload Model (admin)")
    upload_file = st.file_uploader("Model binary (.pt/.bin)")
    if st.button("Upload Model"):
        token = st.session_state.get("token")
        if not token:
            st.warning("Please login as admin to upload")
        elif not upload_file:
            st.warning("Select a file first")
        else:
            try:
                files = {"model_file": (upload_file.name, upload_file.getvalue())}
                headers = {"Authorization": f"Bearer {token}"}
                with httpx.Client(timeout=60.0) as client:
                    r = client.post(f"{api_base}/upload-model", files=files, headers=headers)
                    r.raise_for_status()
                    st.success("Upload successful")
                    st.json(r.json())
            except Exception as e:
                st.error(f"Upload failed: {e}")

st.markdown("---")
st.caption(f"UI last loaded: {datetime.utcnow().isoformat()}Z")
