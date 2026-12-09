from agent import YouTubeAgent
from llm import create_llm


def main() -> None:
    agent = YouTubeAgent(create_llm())
    print("Agente YouTube: pergunte sobre vídeos, transcrições ou tendências.")
    print("Digite 'exit' ou 'quit' para encerrar.")

    while True:
        query = input("Você: ").strip()
        if query.lower() in {"exit", "quit", "sair"}:
            print("Até logo.")
            return
        if not query:
            continue
        print(f"Agente: {agent.run(query)}")


if __name__ == "__main__":
    main()
