from agent import ToolCallingAgent
from llm import create_llm


def main() -> None:
    tool_calling_agent = ToolCallingAgent(create_llm())
    print("Agente de ferramentas: digite uma pergunta ou 'exit' para sair.")
    while True:
        user_input = input("Você: ").strip()
        if user_input.lower() in {"exit", "quit", "sair"}:
            print("Até logo.")
            return
        if not user_input:
            continue

        print(f"Agente: {tool_calling_agent.run(user_input)}")


if __name__ == "__main__":
    main()
