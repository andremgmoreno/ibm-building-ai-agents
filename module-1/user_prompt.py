from agent import add_agent


USER_PROMPTS = [
    "What is the population of Canada according to Wikipedia? Multiply it by 0.75.",
    "What is the population of Japan according to Wikipedia? Add 1,000,000 to it.",
    "What is the population of Brazil according to Wikipedia? Subtract 10,000,000 from it.",
    "What is the population of France according to Wikipedia? Divide it by 2.",
]


def main() -> None:
    for index, prompt in enumerate(USER_PROMPTS, start=1):
        response = add_agent.invoke({"messages": [("human", prompt)]})
        answer = response["messages"][-1].content
        print(f"Test {index}: {prompt}")
        print(answer)
        print()


if __name__ == "__main__":
    main()

