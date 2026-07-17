import ollama
import datetime
from rich.console import Console
from rich.markdown import Markdown

console = Console()

MODEL = "llama3.2"


def ask_ai(prompt):

    system_prompt = """
You are an AI Research Assistant.

When researching:

1. Give an overview.
2. Explain in detail.
3. Include advantages.
4. Include disadvantages.
5. Mention applications.
6. Mention latest developments.
7. Give future scope.
8. End with a concise summary.

Respond using Markdown formatting.
"""

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


def save_history(question, answer):

    with open("history.txt", "a", encoding="utf-8") as f:
        f.write("\n")
        f.write("=" * 80)
        f.write("\n")
        f.write(str(datetime.datetime.now()))
        f.write("\n\nQuestion:\n")
        f.write(question)
        f.write("\n\nAnswer:\n")
        f.write(answer)
        f.write("\n")


def save_notes(answer):

    with open("notes.txt", "a", encoding="utf-8") as f:
        f.write("\n")
        f.write("=" * 80)
        f.write("\n")
        f.write(answer)
        f.write("\n")


def main():

    console.print("[bold green]AI Research Assistant[/bold green]")

    while True:

        console.print("\n")

        topic = input("Research Topic (exit to quit): ")

        if topic.lower() == "exit":
            break

        console.print("\nResearching...\n")

        answer = ask_ai(topic)

        console.print(Markdown(answer))

        save_history(topic, answer)

        save = input("\nSave to notes? (y/n): ")

        if save.lower() == "y":
            save_notes(answer)
            console.print("[green]Saved.[/green]")

        while True:

            follow = input("\nAsk follow-up question (Enter to skip): ")

            if follow == "":
                break

            response = ask_ai(
                f"""
Topic:
{topic}

Previous Answer:
{answer}

Follow-up Question:
{follow}
"""
            )

            console.print(Markdown(response))

            save_history(follow, response)


if __name__ == "__main__":
    main()