import streamlit as st

# Configuração da página
st.set_page_config(page_title="Checklist de Viagem", page_icon="✈️", layout="wide")

# Título
st.markdown(
    "<h1 style='text-align:center; color:#1E90FF;'>☁️ Checklist de Viagem ☀️</h1>",
    unsafe_allow_html=True
)
st.write("Organize seus itens de viagem com praticidade! ✅")

# Categorias e itens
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

# Inicializa estado
if "checklist" not in st.session_state:
    st.session_state.checklist = {
        cat: {item: False for item in itens} for cat, itens in categorias.items()
    }

# Função para calcular progresso de cada categoria
def progresso_categoria(cat):
    itens = st.session_state.checklist[cat]
    total = len(itens)
    feito = sum(1 for v in itens.values() if v)
    return feito / total if total > 0 else 0

# Função para calcular progresso geral
def progresso_geral():
    total_itens = sum(len(itens) for itens in st.session_state.checklist.values())
    total_feito = sum(
        1 for itens in st.session_state.checklist.values() for v in itens.values() if v
    )
    return total_feito / total_itens if total_itens > 0 else 0

# Mostrar categorias com checkboxes e progresso
for cat, itens in st.session_state.checklist.items():
    st.markdown(f"### 🌎 {cat}")
    cols = st.columns(2)
    for i, item in enumerate(itens.keys()):
        col = cols[i % 2]
        with col:
            st.session_state.checklist[cat][item] = st.checkbox(
                item, value=st.session_state.checklist[cat][item]
            )
    # Barra de progresso da categoria
    pct = progresso_categoria(cat)
    st.progress(pct)
    st.markdown(f"Progresso da categoria: {pct*100:.1f}% ✅")

# Barra de progresso geral
st.markdown("---")
pct_geral = progresso_geral()
st.progress(pct_geral)
st.markdown(f"<h3 style='text-align:center;'>Progresso geral do checklist: {pct_geral*100:.1f}% ✅</h3>", unsafe_allow_html=True)

st.info("💡 Dica: marque os itens conforme for preparando sua mala!")
