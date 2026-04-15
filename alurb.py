from groq import Groq
import os

# 1. Setup the API Key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("Error: GROQ_API_KEY not found in environment.")
    print("Run this first: export GROQ_API_KEY='your_gsk_key'")
    exit()

client = Groq(api_key=api_key)

# 2. Conversation Memory Initialization
messages = [
    {
        "role": "system",
        "content": "You are Alurb AI, an expert assistant for coding, cybersecurity, and tech evolution. You provide concise, accurate, and helpful technical guidance."
    }
]

def ask_ai(prompt):
    # Add User message to memory
    messages.append({"role": "user", "content": prompt})

    # Updated to Llama 3.1 8B (Fast & Accurate)
    chat = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages
    )

    # Extract response
    reply = chat.choices[0].message.content
    
    # Add Assistant message to memory
    messages.append({"role": "assistant", "content": reply})

    print(f"\nAlurb AI > {reply}\n")

# --- MAIN LOOP ---
print("-" * 30)
print("  ALURB AI: EVOLVE & CODE  ")
print("-" * 30)
print("Type 'exit' to quit.\n")

while True:
    try:
        user_input = input("You > ")

        if user_input.lower() in ["exit", "quit"]:
            print("Keep evolving. Goodbye 👋")
            break

        if not user_input.strip():
            continue

        ask_ai(user_input)

    except KeyboardInterrupt:
        print("\nSession ended. Goodbye 👋")
        break
    except Exception as e:
        print(f"Error: {e}")

