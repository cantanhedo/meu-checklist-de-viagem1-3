import streamlit as st

# Configurações da página
st.set_page_config(page_title="Checklist de Viagem", page_icon="✈️", layout="wide")

# Título do app
st.markdown(
    "<h1 style='text-align:center; color:#1E90FF;'>☁️ Checklist de Viagem ☀️</h1>",
    unsafe_allow_html=True
)

st.write("Organize seus itens de viagem com praticidade! ✅")

# Categorias fixas e itens
categorias = {
    "Dormir & Conforto": [
        "Colchonete ou colchão inflável",
        "Coberta",
        "Travesseiro",
        "Agasalho"
    ],
    "Roupas": [
        "3 camisetas",
        "1 calça",
        "1 bermuda ou 2 saias/vestidos",
        "Boné ou chapéu"
    ],
    "Higiene Pessoal": [
        "Kit higiene pessoal",
        "Toalha",
        "Antitranspirante",
        "Protetor solar"
    ],
    "Utensílios & Alimentação": [
        "Prato plástico",
        "Garfo ou colher plástico",
        "Garrafa pequena de água"
    ],
    "Extras Importantes": [
        "Roupa de banho",
        "1 par de chinelos",
        "Documentos pessoais",
        "Carregador de celular",
        "Remédios pessoais",
        "Dinheiro ou cartão"
    ]
}

# Inicializa o estado da sessão
if "checklist" not in st.session_state:
    st.session_state.checklist = {
        cat: {item: False for item in itens} for cat, itens in categorias.items()
    }

# Mostrar categorias e checkboxes
for cat, itens in st.session_state.checklist.items():
    st.markdown(f"### 🌎 {cat}")
    cols = st.columns(2)
    for i, item in enumerate(itens.keys()):
        col = cols[i % 2]
        with col:
            st.session_state.checklist[cat][item] = st.checkbox(
                item, value=st.session_state.checklist[cat][item]
            )

# Calcula progresso geral
total = sum(len(itens) for itens in st.session_state.checklist.values())
feito = sum(
    1 for itens in st.session_state.checklist.values() for v in itens.values() if v
)
percentual = (feito / total) * 100 if total > 0 else 0

st.progress(percentual / 100)
st.markdown(
    f"<h3 style='text-align:center;'>Progresso geral: {percentual:.1f}% ✅</h3>",
    unsafe_allow_html=True
)

st.markdown("---")
st.info("💡 Dica: marque os itens conforme for preparando sua mala!")

