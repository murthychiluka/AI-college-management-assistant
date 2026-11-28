
from agent.ai_agent import ask_agent

print("College Management AI Assistant")
print("Type 'exit' to quit")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    response = ask_agent(user_input)

    print("\nAI Assistant:", response)
