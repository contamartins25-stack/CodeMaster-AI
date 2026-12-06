
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Carrega as configurações do arquivo .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL = "gemini-3.1-flash-lite"


def carregar_instrucoes():
    """Carrega as instruções personalizadas do CodeMaster AI."""
    caminho = Path(__file__).parent / "system_instructions.txt"

    if not caminho.exists():
        raise FileNotFoundError(
            "O arquivo system_instructions.txt não foi encontrado."
        )

    instrucoes = caminho.read_text(encoding="utf-8").strip()

    if not instrucoes:
        raise ValueError("O arquivo de instruções está vazio.")

    return instrucoes


def iniciar_assistente():
    if not API_KEY:
        print("ERRO: chave GEMINI_API_KEY não encontrada no arquivo .env.")
        return

    try:
        instrucoes = carregar_instrucoes()

        cliente = genai.Client(api_key=API_KEY)

        chat = cliente.chats.create(
            model=MODEL,
            config=types.GenerateContentConfig(
                system_instruction=instrucoes
            )
        )

        print("\n" + "=" * 50)
        print("       CODEMASTER AI - ASSISTENTE DE PROGRAMAÇÃO")
        print("=" * 50)
        print("Olá! Sou o CodeMaster AI.")
        print("Digite sua dúvida sobre programação.")
        print("Digite 'sair' para encerrar.\n")

        while True:
            pergunta = input("Você: ").strip()

            if not pergunta:
                continue

            if pergunta.lower() in ("sair", "exit", "quit"):
                print("\nCodeMaster AI encerrado. Até mais!")
                break

            print("\nCodeMaster AI: ", end="", flush=True)

            try:
                resposta = chat.send_message_stream(pergunta)

                for parte in resposta:
                    if parte.text:
                        print(parte.text, end="", flush=True)

                print("\n")

            except Exception as erro:
                print(f"\nNão foi possível obter a resposta: {erro}\n")

    except Exception as erro:
        print(f"\nErro ao iniciar o CodeMaster AI: {erro}")


if __name__ == "__main__":
    iniciar_assistente()
