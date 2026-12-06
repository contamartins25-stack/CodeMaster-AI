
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

/* Fundo geral */
.stApp {
    background: linear-gradient(135deg, #080d1a 0%, #10172a 55%, #11152b 100%);
    color: #f1f5f9;
}

/* Área principal */
.block-container {
    max-width: 1050px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* Barra lateral */
[data-testid="stSidebar"] {
    background: #0b1120;
    border-right: 1px solid #202b43;
}

[data-testid="stSidebar"] > div {
    padding-top: 2rem;
}

/* Títulos */
h1, h2, h3 {
    color: #f8fafc !important;
}

/* Texto */
p, label, span {
    color: #cbd5e1;
}

/* Botões */
.stButton > button {
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.65rem 1rem;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton > button:hover {
    border: none;
    filter: brightness(1.15);
    transform: translateY(-1px);
}

/* Campo de mensagem */
[data-testid="stChatInput"] {
    width: 100%;
    border: 1px solid #475569;
    border-radius: 14px;
    background: #111c31;
    box-sizing: border-box;
}

/* Área de texto */
[data-testid="stChatInput"] textarea {
    background: #111c31 !important;
    color: #ffffff !important;
    font-size: 16px !important;
    min-height: 55px;
}

/* Texto de orientação */
[data-testid="stChatInput"] textarea::placeholder {
    color: #cbd5e1 !important;
    opacity: 1;
}

/* Ajustes para celulares */
@media (max-width: 768px) {
    [data-testid="stChatInput"] {
        width: 100%;
        border-radius: 12px;
    }

    [data-testid="stChatInput"] textarea {
        font-size: 16px !important;
        min-height: 60px;
    }
}

[data-testid="stChatInput"] textarea {
    color: #f8fafc !important;
}

/* Mensagens do chat */
[data-testid="stChatMessage"] {
    background: rgba(22, 33, 55, 0.78);
    border: 1px solid #263650;
    border-radius: 16px;
    padding: 1rem;
    margin-bottom: 1rem;
}

/* Blocos de código */
[data-testid="stCodeBlock"] {
    border: 1px solid #334155;
    border-radius: 12px;
}

/* Divisores */
hr {
    border-color: #263650;
}

/* Cartão de apresentação */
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
    color: #dbeafe;
    font-size: 1.05rem;
}

/* Etiqueta */
.tag {
    display: inline-block;
    background: rgba(96, 165, 250, 0.15);
    color: #93c5fd;
    border: 1px solid rgba(96, 165, 250, 0.35);
    padding: 5px 12px;
    border-radius: 20px;
    font-size: 0.8rem;
    margin-bottom: 12px;
}

/* Cartões de recursos */
.feature-card {
    background: #111c31;
    border: 1px solid #263650;
    border-radius: 14px;
    padding: 1rem;
    min-height: 115px;
}

.feature-card strong {
    color: #e2e8f0;
    display: block;
    margin-bottom: 7px;
}

.feature-card small {
    color: #94a3b8;
}

/* Rodapé */
.footer {
    text-align: center;
    color: #64748b;
    font-size: 0.8rem;
    padding-top: 2rem;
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
