
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types


# ==========================================
# CONFIGURAÇÕES
# ==========================================

BASE_DIR = Path(__file__).parent

load_dotenv(BASE_DIR / ".env")


API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    try:
        API_KEY = st.secrets["GEMINI_API_KEY"]
    except (KeyError, FileNotFoundError):
        API_KEY = None

MODEL = "gemini-3.1-flash-lite"

st.set_page_config(
    page_title="CodeMaster AI",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded"
)



# ==========================================
# IDENTIDADE VISUAL
# ==========================================

st.markdown("""
<style>

/* FUNDO GERAL */
.stApp {
    background: linear-gradient(135deg, #080d1a 0%, #10172a 55%, #11152b 100%);
    color: #f1f5f9;
}

/* ÁREA PRINCIPAL */
.block-container {
    max-width: 1050px;
    padding: 2rem 2rem 3rem;
}

/* BARRA LATERAL */
[data-testid="stSidebar"] {
    background: #0b1120;
    border-right: 1px solid #263650;
}

/* TÍTULOS */
h1, h2, h3, h4, h5, h6 {
    color: #f8fafc !important;
}

/* TEXTOS DO CONTEÚDO */
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] td,
[data-testid="stMarkdownContainer"] th {
    color: #e2e8f0 !important;
    line-height: 1.7 !important;
    font-size: 16px;
}

/* LINKS */
a {
    color: #93c5fd !important;
}

/* BOTÕES */
.stButton > button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: #ffffff !important;
    border: none;
    border-radius: 10px;
    padding: 0.65rem 1rem;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton > button:hover {
    filter: brightness(1.15);
    transform: translateY(-1px);
}

/* CAMPO DE MENSAGEM */
[data-testid="stChatInput"] {
    background: #111c31 !important;
    border: 1px solid #475569 !important;
    border-radius: 16px !important;
    box-shadow: 0 4px 18px rgba(0, 0, 0, 0.25);
    width: 100%;
}

/* ACABAMENTO DO CAMPO DE PERGUNTA */
[data-testid="stChatInput"] {
    background: #111c31 !important;
    border: 1px solid #475569 !important;
    border-radius: 16px !important;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.30) !important;
    padding: 5px !important;
}

/* ÁREA DE DIGITAÇÃO */
[data-testid="stChatInput"] textarea {
    color: #f8fafc !important;
    background: transparent !important;
    font-size: 16px !important;
    padding: 12px !important;
}

/* BOTÃO DE ENVIO */
[data-testid="stChatInput"] button {
    background: linear-gradient(135deg, #2563eb, #7c3aed) !important;
    border-radius: 12px !important;
    color: white !important;
}

/* CELULAR */
@media (max-width: 768px) {
    [data-testid="stChatInput"] {
        margin: 0 auto !important;
        width: 100% !important;
        border-radius: 13px !important;
    }

    [data-testid="stChatInput"] textarea {
        font-size: 16px !important;
        min-height: 48px !important;
    }
}

/* ÁREA INTERNA DO CAMPO */
[data-testid="stChatInput"] > div {
    background: transparent !important;
    border-radius: 16px !important;
}

/* TEXTO DIGITADO */
[data-testid="stChatInput"] textarea {
    background: transparent !important;
    color: #f8fafc !important;
    font-size: 16px !important;
    line-height: 1.5 !important;
    caret-color: #93c5fd;
}

/* PLACEHOLDER */
[data-testid="stChatInput"] textarea::placeholder {
    color: #94a3b8 !important;
    opacity: 1 !important;
}

/* BOTÃO DE ENVIAR */
[data-testid="stChatInput"] button {
    background: linear-gradient(135deg, #2563eb, #7c3aed) !important;
    color: white !important;
    border-radius: 10px !important;
    border: none !important;
}

/* MENSAGENS DO CHAT */
[data-testid="stChatMessage"] {
    background: rgba(22, 33, 55, 0.92);
    border: 1px solid #263650;
    border-radius: 16px;
    padding: 1rem;
    margin-bottom: 1rem;
}

/* TEXTO DENTRO DAS MENSAGENS */
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] li {
    color: #e2e8f0 !important;
    line-height: 1.75 !important;
}

/* CÓDIGOS */
[data-testid="stCodeBlock"] {
    border: 1px solid #475569;
    border-radius: 12px;
}

[data-testid="stCodeBlock"] pre {
    overflow-x: auto !important;
}

/* TABELAS */
[data-testid="stMarkdownContainer"] table {
    width: 100%;
    border-collapse: collapse;
    display: block;
    overflow-x: auto;
}

[data-testid="stMarkdownContainer"] th {
    background: #263650 !important;
    color: #ffffff !important;
}

[data-testid="stMarkdownContainer"] td {
    background: #111c31;
    color: #e2e8f0 !important;
}

/* DIVISORES */
hr {
    border-color: #334155;
}

/* CARTÃO DE APRESENTAÇÃO */
.hero-card {
    background: linear-gradient(135deg, #172554, #312e81);
    border: 1px solid #3b4b91;
    border-radius: 20px;
    padding: 2rem;
    margin-bottom: 2rem;
}

.hero-card h1 {
    margin-bottom: 0.4rem;
    font-size: 2.4rem;
}

.hero-card p {
    color: #dbeafe !important;
    font-size: 1.05rem;
}

/* ETIQUETA */
.tag {
    display: inline-block;
    background: rgba(96, 165, 250, 0.15);
    color: #93c5fd !important;
    border: 1px solid rgba(96, 165, 250, 0.35);
    padding: 5px 12px;
    border-radius: 20px;
    font-size: 0.8rem;
    margin-bottom: 12px;
}

/* CARTÕES DE RECURSOS */
.feature-card {
    background: #111c31;
    border: 1px solid #263650;
    border-radius: 14px;
    padding: 1rem;
    min-height: 115px;
}

.feature-card strong {
    color: #f1f5f9 !important;
    display: block;
    margin-bottom: 7px;
}

.feature-card small {
    color: #cbd5e1 !important;
}

/* RODAPÉ */
.footer {
    text-align: center;
    color: #94a3b8 !important;
    font-size: 0.8rem;
    padding-top: 2rem;
}

/* AJUSTES PARA CELULARES */
@media (max-width: 768px) {

    .block-container {
        padding: 1rem 0.8rem 2rem;
    }

    .hero-card {
        padding: 1.3rem;
        border-radius: 16px;
    }

    .hero-card h1 {
        font-size: 1.8rem;
    }

    [data-testid="stChatMessage"] {
        padding: 0.85rem;
        border-radius: 13px;
    }

    [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] li {
        font-size: 15px !important;
        line-height: 1.7 !important;
    }

    [data-testid="stChatInput"] {
        border-radius: 13px !important;
        width: 100%;
    }

    [data-testid="stChatInput"] textarea {
        font-size: 16px !important;
        min-height: 48px;
    }

    [data-testid="stMarkdownContainer"] table {
        font-size: 13px;
    }
}

</style>
""", unsafe_allow_html=True)



# ==========================================
# INSTRUÇÕES DO ASSISTENTE
# ==========================================

def carregar_instrucoes():
    arquivo = BASE_DIR / "system_instructions.txt"

    if not arquivo.exists():
        raise FileNotFoundError(
            "O arquivo system_instructions.txt não foi encontrado."
        )

    instrucoes = arquivo.read_text(encoding="utf-8").strip()

    if not instrucoes:
        raise ValueError("O arquivo de instruções está vazio.")

    return instrucoes


# ==========================================
# INICIALIZAÇÃO DO GEMINI
# ==========================================

def iniciar_chat():
    if not API_KEY:
        raise ValueError(
            "A chave GEMINI_API_KEY não foi encontrada no arquivo .env."
        )

    instrucoes = carregar_instrucoes()

    cliente = genai.Client(api_key=API_KEY)

    chat = cliente.chats.create(
        model=MODEL,
        config=types.GenerateContentConfig(
            system_instruction=instrucoes
        )
    )

    return cliente, chat


# ==========================================
# ESTADO DA CONVERSA
# ==========================================

if "chat" not in st.session_state:
    try:
        cliente, chat = iniciar_chat()

        st.session_state.cliente = cliente
        st.session_state.chat = chat
        st.session_state.messages = []

    except Exception as erro:
        st.error(f"Não foi possível iniciar o CodeMaster AI: {erro}")
        st.stop()


# ==========================================
# BARRA LATERAL
# ==========================================

with st.sidebar:

    st.markdown("# 💻 CodeMaster AI")

    st.markdown(
        "<span class='tag'>● Assistente de programação</span>",
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("### Seu assistente")

    st.write(
        "Uma inteligência artificial dedicada a ajudar "
        "com programação, lógica e desenvolvimento de software."
    )

    if st.button("＋ Nova conversa", use_container_width=True):

        try:
            cliente, chat = iniciar_chat()

            st.session_state.cliente = cliente
            st.session_state.chat = chat
            st.session_state.messages = []

            st.rerun()

        except Exception as erro:
            st.error(f"Erro ao iniciar nova conversa: {erro}")

    st.markdown("---")

    st.markdown("### ⚙️ Informações")

    st.caption(f"Modelo: {MODEL}")
    st.caption("Motor de IA: Google Gemini")
    st.caption("Interface: Streamlit")

    st.markdown("---")

    st.caption("CodeMaster AI • Projeto acadêmico")


# ==========================================
# CABEÇALHO PRINCIPAL
# ==========================================

st.markdown("""
<div class="hero-card">
    <span class="tag">INTELIGÊNCIA ARTIFICIAL PARA DESENVOLVEDORES</span>
    <h1>CodeMaster AI 💻</h1>
    <p>
        Seu parceiro inteligente para aprender, criar e resolver
        desafios de programação.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# APRESENTAÇÃO INICIAL
# ==========================================

if not st.session_state.messages:

    st.markdown("### Como posso ajudar você hoje?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <strong>🐍 Programação</strong>
            <small>Aprenda linguagens e conceitos de programação.</small>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <strong>🧠 Lógica</strong>
            <small>Entenda algoritmos e resolva problemas.</small>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <strong>🛠️ Desenvolvimento</strong>
            <small>Crie, analise e melhore seus códigos.</small>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.info(
        "Digite sua dúvida no campo abaixo para começar uma conversa."
    )


# ==========================================
# HISTÓRICO DE MENSAGENS
# ==========================================

for mensagem in st.session_state.messages:

    with st.chat_message(mensagem["role"]):
        st.markdown(mensagem["content"])



# ==========================================
# ENVIO DE MENSAGENS
# ==========================================

pergunta = st.chat_input("Pergunte algo sobre programação...")

if pergunta:

    st.session_state.messages.append({
        "role": "user",
        "content": pergunta
    })

    with st.chat_message("user"):
        st.markdown(pergunta)

    with st.chat_message("assistant"):

        try:
            # Recebe as respostas em formato de streaming
            fluxo = st.session_state.chat.send_message_stream(pergunta)

            # Extrai somente o texto de cada resposta
            def gerar_texto():
                for parte in fluxo:
                    if parte.text:
                        yield parte.text

            # Exibe somente o texto no Streamlit
            resposta = st.write_stream(gerar_texto())

            # Salva a resposta no histórico
            st.session_state.messages.append({
                "role": "assistant",
                "content": resposta
            })

        except Exception as erro:
            st.error(f"Ocorreu um erro ao gerar a resposta: {erro}")

            st.session_state.messages.pop()



# ==========================================
# RODAPÉ
# ==========================================

st.markdown("""
<div class="footer">
    CodeMaster AI • Desenvolvido com Python, Streamlit e Google Gemini
</div>
""", unsafe_allow_html=True)
