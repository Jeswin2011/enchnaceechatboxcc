import random


def respond_to_emotion(emotion):
    emotions = {
        'happy': ["I'm glad you're happy!', 'Yay, happiness!"],
        'sad': ["I'm sorry to hear that you're feeling sad.', 'It's okay, things will get better."],
        'angry': ['Take a deep breath, everything will be alright.', 'I understand, try to stay calm.']
    }
    return random.choice(emotions.get(emotion, ["I'm not sure how you're feeling, but I'm here for you!"]))


def chat():
    print("Hello! How can I assist you today?")
    while True:
        user_input = input("You: ").lower()

        if 'happy' in user_input:
            print("Chatbot: " + respond_to_emotion('happy'))
        elif 'sad' in user_input:
            print("Chatbot: " + respond_to_emotion('sad'))
        elif 'angry' in user_input:
            print("Chatbot: " + respond_to_emotion('angry'))
        elif 'exit' in user_input or 'bye' in user_input:
            print("Chatbot: Goodbye! Have a great day!")
            break
        elif 'repeat' in user_input:
            print("Chatbot: Sure, let's continue the conversation!")
        else:
            print("Chatbot: I didnt quite get that. Could you tell me more?")


chat()
