from agent import data_agent


def main() -> None:
    print("DataWizard: ask questions about the module-2 CSV datasets (type 'exit' to quit).")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye.")
            return
        if not user_input:
            continue

        response = data_agent.invoke({"messages": [{"role": "user", "content": user_input}]})
        print(f"DataWizard: {response['messages'][-1].text}")


if __name__ == "__main__":
    main()
