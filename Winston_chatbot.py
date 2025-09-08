from groq import Groq

client = Groq(api_key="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")

def generate_response(prompt):
    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {"role": "system", "content": "You are a helpful assistant named Winston."},
            {"role": "user", "content": prompt}
        ],
    )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Exiting the chatbot. Goodbye!")
            break
        response = generate_response(user_input)
        print(f"Bot: {response}")