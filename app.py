import streamlit as st
from utils.openai_helper import analizar_vacante

st.set_page_config(
    page_title="Fernando AI Recruiter",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Fernando AI Recruiter")
st.caption("Asistente para analizar vacantes, adaptar CV y preparar postulaciones.")

tab1, tab2, tab3, tab4 = st.tabs([
    "📄 Mi CV",
    "💼 Vacante",
    "📊 Análisis",
    "✍️ Carta"
])

with tab1:
    st.header("📄 Cargar mi CV")
    cv_file = st.file_uploader("Sube tu CV en PDF o Word", type=["pdf", "docx"])

    if cv_file:
        st.success(f"CV cargado: {cv_file.name}")

with tab2:
    st.header("💼 Pegar vacante")
    puesto = st.text_input("Nombre del puesto")
    empresa = st.text_input("Empresa")
    vacante = st.text_area("Pega aquí la descripción de la vacante", height=250)

with tab3:
    st.header("📊 Análisis de compatibilidad con IA")

    if st.button("Analizar vacante con IA"):
        if not vacante:
            st.warning("Primero pega la descripción de la vacante.")
        else:
            with st.spinner("Analizando vacante con IA..."):
                resultado = analizar_vacante(vacante)
                st.markdown(resultado)

with tab4:
    st.header("✍️ Carta de presentación")

    if st.button("Generar carta base"):
        st.write("""
Estimado equipo de reclutamiento:

Me interesa postularme a esta vacante, ya que mi experiencia en análisis financiero,
SAP Business One, Power BI y automatización de reportes se alinea con las necesidades del puesto.

Quedo atento a la oportunidad de conversar.

Saludos,
Fernando Ríos
""")