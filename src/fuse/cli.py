from langchain_core.messages import HumanMessage, AIMessageChunk

from fuse.agent.graph import graph


def main():
    messages = []

    print("Welcome to Fuse! Type 'exit' to quit.\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() in ["exit", "quit"]:
                break

            if not user_input:
                continue

            inputs = {
                "messages": messages + [
                    HumanMessage(content=user_input)
                ]
            }

            print("Fuse: ", end="", flush=True)

            for mode, data in graph.stream(
                inputs,
                stream_mode=["messages", "values"]
            ):
                if mode == "messages":
                    msg_chunk, metadata = data

                    if isinstance(msg_chunk, AIMessageChunk):
                        print(msg_chunk.text, end="", flush=True)

                elif mode == "values":
                    latest_messages = data["messages"]

            messages = latest_messages

            print("\n")

        except (KeyboardInterrupt, EOFError):
            break

        except Exception as e:
            print(f"Error: {e}")

    print("\nGoodbye!")


if __name__ == "__main__":
    main()