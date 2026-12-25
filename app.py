import streamlit as st
from knowledge_graph import build_graph, draw_graph
from diagnosis import diagnose, get_explanation

st.set_page_config(page_title="Ayurvedic System")

st.title("🌿 Ayurvedic Dosha Diagnosis System")

# Symptom list for dropdown
all_symptoms = [
    "dry skin", "anxiety", "constipation",
    "acidity", "anger", "burning sensation",
    "weight gain", "lethargy", "cold"
]

#    Multi-select dropdown
selected_symptoms = st.multiselect(
    "Select your symptoms:",
    all_symptoms
)

# Diagnose
if st.button("Diagnose"):
    if selected_symptoms:
        dosha = diagnose(selected_symptoms)
        explanation = get_explanation(dosha)

        st.success(f"Predicted Dosha: {dosha}")

        st.subheader("🔍 Explanation")
        st.write("**Causes:**", ", ".join(explanation["cause"]))
        st.write("**Symptoms:**", ", ".join(explanation["symptoms"]))
        st.write("**Treatment:**", ", ".join(explanation["treatment"]))
    else:
        st.warning("Please select at least one symptom")

# Knowledge Graph
if st.button("Show Knowledge Graph"):
    G = build_graph()
    fig = draw_graph(G)
    st.pyplot(fig)