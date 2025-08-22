def chatbot():
    print("🤖 Chatbot: Hello! I'm your simple chatbot. Type 'bye' to exit.\n")
    
    while True:
        user_input = input("You: ").lower().strip()  # take input in lowercase
        
        # Rule-based replies
        if user_input in ["hello", "hi", "hii", "hey"]:
            print("🤖 Chatbot: Hii! buddy")
        
        elif user_input in ["how are you", "how r u"]:
            print("🤖 Chatbot: I'm fine, thanks! How about you?")
        
        elif user_input in ["i am fine", "i am good", "good", "fine","i'm fine","i am also fine"]:
            print("🤖 Chatbot: That's great to hear! 😊")
        
        elif user_input in ["tell me a joke","joke"]:
            print("🤖 Chatbot:Why don’t programmers like nature?\n👉 Because it has too many bugs! 🐛💻")
        
        elif user_input in ["what are you doing", "what's up"]:
            print("🤖 Chatbot: Just chatting with you! 😉")

        elif user_input in ["nice","nice joke","nice one"]:
            print("🤖 Chatbot: Thanks for your appreciation.")

        elif user_input in ["welcome","you're welcome","you are welcome"]:
            print("🤖 Chatbot: Thats your pleasure \n you have good personality")
        
        elif user_input in ["thank you", "thanks"]:
            print("🤖 Chatbot: You're welcome! 🌸")
        
        elif user_input in ["bye", "goodbye", "see you"]:
            print("🤖 Chatbot: Goodbye! Have a nice day 🙂")
            break
        
        else:
            print("🤖 Chatbot: Sorry, I don't understand that. Can you say something else?")
            

# Run the chatbot
chatbot()
