"""
🚀 Leapy CS Assistant — Interface Streamlit
============================================
Assistente local de Customer Success com busca semântica
sobre documentos da empresa. 100% offline, sem APIs externas.
"""

import streamlit as st
from pathlib import Path
from datetime import datetime

from generate_docs import generate_documents, DOCS_DIR
from engine import create_engine, TFIDFEngine, SearchResult

# ─── Configuração da Página ─────────────────────────────────────────────────

st.set_page_config(
    page_title="Leapy CS Assistant",
    page_icon="🟢",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CSS Customizado ────────────────────────────────────────────────────────

st.markdown("""
<style>
    /* ── Fontes ── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* ── Tema Geral ── */
    .stApp {
        background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%);
    }

    /* ── Header Principal ── */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem 2.5rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(102, 126, 234, 0.3);
        position: relative;
        overflow: hidden;
    }
    .main-header::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -20%;
        width: 300px;
        height: 300px;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
        border-radius: 50%;
    }
    .main-header h1 {
        color: #ffffff;
        font-size: 2rem;
        font-weight: 800;
        margin: 0 0 0.3rem 0;
        letter-spacing: -0.5px;
    }
    .main-header p {
        color: rgba(255,255,255,0.85);
        font-size: 1rem;
        margin: 0;
        font-weight: 400;
    }

    /* ── Cards de Resultado ── */
    .result-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .result-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.2);
    }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    }
    [data-testid="stSidebar"] .stMarkdown h1,
    [data-testid="stSidebar"] .stMarkdown h2,
    [data-testid="stSidebar"] .stMarkdown h3 {
        color: #667eea;
    }

    /* ── Badge de status ── */
    .status-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .badge-online {
        background: rgba(16, 185, 129, 0.15);
        color: #10b981;
        border: 1px solid rgba(16, 185, 129, 0.3);
    }
    .badge-docs {
        background: rgba(102, 126, 234, 0.15);
        color: #667eea;
        border: 1px solid rgba(102, 126, 234, 0.3);
    }

    /* ── Keyword Tag ── */
    .keyword-tag {
        display: inline-block;
        background: rgba(102, 126, 234, 0.2);
        color: #a5b4fc;
        padding: 0.15rem 0.6rem;
        border-radius: 6px;
        font-size: 0.8rem;
        margin: 0.15rem;
        border: 1px solid rgba(102, 126, 234, 0.3);
    }

    /* ── Divider customizado ── */
    .custom-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent 0%, rgba(102,126,234,0.4) 50%, transparent 100%);
        margin: 1.5rem 0;
        border: none;
    }

    /* ── Métricas ── */
    .metric-card {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
    }
    .metric-value {
        font-size: 1.8rem;
        font-weight: 700;
        color: #667eea;
        line-height: 1.2;
    }
    .metric-label {
        font-size: 0.75rem;
        color: rgba(255, 255, 255, 0.5);
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-top: 0.25rem;
    }

    /* ── Histórico de Chat ── */
    .chat-message-user {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.8rem 1.2rem;
        border-radius: 12px 12px 4px 12px;
        margin: 0.5rem 0;
        max-width: 80%;
        margin-left: auto;
        font-size: 0.95rem;
    }
    .chat-message-bot {
        background: rgba(255, 255, 255, 0.08);
        color: rgba(255, 255, 255, 0.9);
        padding: 0.8rem 1.2rem;
        border-radius: 12px 12px 12px 4px;
        margin: 0.5rem 0;
        max-width: 90%;
        font-size: 0.95rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }

    /* ── Animação de entrada ── */
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .animate-in {
        animation: fadeInUp 0.5s ease-out;
    }

    /* ── Score bar ── */
    .score-bar-container {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 8px;
        overflow: hidden;
        height: 8px;
        margin-top: 0.5rem;
    }
    .score-bar-fill {
        height: 100%;
        border-radius: 8px;
        transition: width 0.8s ease;
    }
</style>
""", unsafe_allow_html=True)


# ─── Inicialização do Estado ────────────────────────────────────────────────

@st.cache_resource
def init_engine() -> TFIDFEngine:
    """Inicializa o motor de busca (cached para performance)."""
    generate_documents()
    engine = create_engine()
    return engine


def init_session_state():
    """Inicializa variáveis de sessão."""
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "query_count" not in st.session_state:
        st.session_state.query_count = 0


# ─── Componentes Visuais ────────────────────────────────────────────────────

def render_header():
    """Renderiza o header principal."""
    st.markdown("""
    <div class="main-header animate-in">
        <h1>🟢 Leapy CS Assistant</h1>
        <p>Assistente inteligente de Customer Success · Busca semântica local · 100% offline</p>
    </div>
    """, unsafe_allow_html=True)


def render_sidebar(engine: TFIDFEngine):
    """Renderiza a sidebar com informações do sistema."""
    with st.sidebar:
        st.markdown("## 🟢 Leapy")
        st.markdown('<span class="status-badge badge-online">● Sistema Online</span>',
                    unsafe_allow_html=True)

        st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

        # Estatísticas
        stats = engine.get_document_stats()
        st.markdown("### 📊 Estatísticas do Motor")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{stats['total_documentos']}</div>
                <div class="metric-label">Documentos</div>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{stats['total_segmentos']}</div>
                <div class="metric-label">Segmentos</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        col3, col4 = st.columns(2)
        with col3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{stats['tamanho_vocabulario']}</div>
                <div class="metric-label">Termos</div>
            </div>
            """, unsafe_allow_html=True)
        with col4:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{st.session_state.query_count}</div>
                <div class="metric-label">Consultas</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

        # Documentos indexados
        st.markdown("### 📁 Documentos Indexados")
        for filename in stats["arquivos"]:
            icon = _get_doc_icon(filename)
            display_name = filename.replace(".txt", "").replace("_", " ").title()
            st.markdown(
                f'<span class="status-badge badge-docs">{icon} {display_name}</span><br>',
                unsafe_allow_html=True,
            )

        st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

        # Tecnologia
        st.markdown("### ⚙️ Tecnologia")
        st.markdown("""
        - 🧠 **Motor**: TF-IDF Local
        - 📐 **Ranking**: Similaridade Cosseno
        - 🐍 **Backend**: Python puro
        - 🎨 **Frontend**: Streamlit
        - 🔒 **Privacidade**: 100% offline
        """)

        st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

        # Sugestões de perguntas
        st.markdown("### 💡 Perguntas Sugeridas")
        suggestions = [
            "Qual a política de reembolso?",
            "Como alterar o e-mail?",
            "Quais integrações estão ativas?",
            "Quanto custa o plano profissional?",
            "Como funciona o período de teste?",
            "Como trocar a titularidade da conta?",
        ]
        for suggestion in suggestions:
            if st.button(f"→ {suggestion}", key=f"sug_{suggestion}", use_container_width=True):
                st.session_state["query_input"] = suggestion
                st.session_state["auto_search"] = True
                st.rerun()


def _get_doc_icon(filename: str) -> str:
    """Retorna ícone baseado no nome do documento."""
    if "reembolso" in filename:
        return "💰"
    elif "cadastro" in filename:
        return "👤"
    elif "integra" in filename:
        return "🔗"
    elif "plano" in filename or "preco" in filename:
        return "💎"
    return "📄"


def render_result(result: SearchResult, index: int = 0):
    """Renderiza um resultado de busca com os 3 pilares."""

    # ── Resposta ──
    st.success(f"**✅ Resposta**\n\n{result.resposta}")

    # ── Fonte ──
    icon = _get_doc_icon(result.fonte)
    st.info(f"**📁 Fonte:** {icon} `{result.fonte}`")

    # ── Score Visual ──
    score_pct = min(result.score * 100, 100)
    if score_pct >= 30:
        bar_color = "linear-gradient(90deg, #10b981 0%, #34d399 100%)"
        label = "Alta"
    elif score_pct >= 15:
        bar_color = "linear-gradient(90deg, #f59e0b 0%, #fbbf24 100%)"
        label = "Média"
    else:
        bar_color = "linear-gradient(90deg, #ef4444 0%, #f87171 100%)"
        label = "Baixa"

    st.markdown(f"""
    <div style="display: flex; align-items: center; gap: 0.8rem; margin: 0.5rem 0;">
        <span style="color: rgba(255,255,255,0.6); font-size: 0.85rem; min-width: 120px;">
            📊 Relevância: <strong style="color: #a5b4fc;">{label}</strong>
        </span>
        <div class="score-bar-container" style="flex: 1;">
            <div class="score-bar-fill" style="width: {score_pct}%; background: {bar_color};"></div>
        </div>
        <span style="color: rgba(255,255,255,0.5); font-size: 0.8rem; min-width: 50px;">
            {result.score:.4f}
        </span>
    </div>
    """, unsafe_allow_html=True)

    # ── Keywords ──
    if result.matched_keywords:
        tags_html = " ".join(
            f'<span class="keyword-tag">{kw}</span>'
            for kw in result.matched_keywords[:8]
        )
        st.markdown(
            f'<div style="margin: 0.5rem 0;">🔑 <strong style="color: rgba(255,255,255,0.6); '
            f'font-size: 0.85rem;">Termos-chave:</strong> {tags_html}</div>',
            unsafe_allow_html=True,
        )

    # ── Raciocínio ──
    st.warning(f"**🧠 Raciocínio**\n\n{result.raciocinio}")


def render_chat_history():
    """Renderiza o histórico de conversas."""
    if st.session_state.chat_history:
        st.markdown("### 💬 Histórico de Consultas")
        st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

        for i, entry in enumerate(reversed(st.session_state.chat_history)):
            with st.expander(
                f"🔍 {entry['query'][:60]}{'...' if len(entry['query']) > 60 else ''} "
                f"— {entry['timestamp']}",
                expanded=(i == 0),
            ):
                render_result(entry["result"])


# ─── Aplicação Principal ────────────────────────────────────────────────────

def main():
    init_session_state()
    engine = init_engine()

    render_header()
    render_sidebar(engine)

    # ── Área de busca ──
    st.markdown("### 🔍 Faça sua pergunta")

    # Detectar se veio de um clique de sugestão
    auto_search = st.session_state.pop("auto_search", False)

    query = st.text_input(
        "Digite sua dúvida sobre as políticas da Leapy:",
        placeholder="Ex: Qual é o prazo para solicitar reembolso?",
        key="query_input",
        label_visibility="collapsed",
    )

    col_search, col_clear, _ = st.columns([1, 1, 4])
    with col_search:
        search_clicked = st.button("🔍 Buscar", type="primary", use_container_width=True)
    with col_clear:
        if st.button("🗑️ Limpar Histórico", use_container_width=True):
            st.session_state.chat_history = []
            st.session_state.query_count = 0
            st.rerun()

    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)

    # ── Processar busca (botão OU sugestão clicada) ──
    if (search_clicked or auto_search) and query.strip():
        st.session_state.query_count += 1

        with st.spinner("🔄 Analisando documentos..."):
            results = engine.search(query.strip(), top_k=3)

        if results:
            # Resultado principal
            st.markdown("### 🎯 Melhor Resultado")
            render_result(results[0])

            # Salvar no histórico
            st.session_state.chat_history.append({
                "query": query.strip(),
                "result": results[0],
                "timestamp": datetime.now().strftime("%H:%M:%S"),
            })

            # Resultados adicionais
            if len(results) > 1:
                st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
                st.markdown("### 📋 Resultados Adicionais")
                for idx, result in enumerate(results[1:], start=2):
                    with st.expander(
                        f"Resultado #{idx} — {_get_doc_icon(result.fonte)} {result.fonte} "
                        f"(score: {result.score:.4f})"
                    ):
                        render_result(result, idx)

    elif search_clicked and not query.strip():
        st.error("⚠️ Por favor, digite uma pergunta antes de buscar.")

    # ── Histórico ──
    if st.session_state.chat_history:
        st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
        render_chat_history()

    # ── Footer ──
    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div style="text-align: center; color: rgba(255,255,255,0.3); font-size: 0.8rem; padding: 1rem 0;">
            Leapy CS Assistant · Motor TF-IDF Local · Desenvolvido com 🐍 Python + Streamlit<br>
            Nenhuma API externa utilizada · 100% offline e privado
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
