def chatbot():
    """
    A rule-based AI chatbot that responds to user inputs using if-else logic.
    Demonstrates foundational AI concepts through explicit decision-making.
    """
    
    print("=" * 50)
    print("🤖 Welcome to DecodeLabs AI Chatbot!")
    print("=" * 50)
    print("Hi! I'm your friendly AI assistant.")
    print("Type 'bye', 'exit', or 'quit' to end our conversation.\n")
    
    # Main conversation loop
    while True:
        # Get user input
        user_input = input("You: ").strip().lower()
        
        # Exit commands
        if user_input in ['bye', 'exit', 'quit', 'goodbye']:
            print("Bot: Goodbye! Thanks for chatting with me. Have a great day! 👋")
            break
        
        # Greetings
        elif user_input in ['hi', 'hello', 'hey', 'greetings']:
            print("Bot: Hello! How can I help you today?")
        
        elif user_input in ['how are you', 'how are you?', 'how do you do']:
            print("Bot: I'm doing great, thank you for asking! How about you?")
        
        # Questions about the bot
        elif user_input in ['what is your name', 'what is your name?', 'who are you', 'who are you?']:
            print("Bot: I'm a rule-based AI chatbot created at DecodeLabs!")
        
        elif user_input in ['what can you do', 'what can you do?', 'help']:
            print("Bot: I can chat with you, answer basic questions, and respond to greetings!")
            print("     Try asking me about myself, the weather, or just say hello!")
        
        # Small talk
        elif user_input in ['good morning', 'morning']:
            print("Bot: Good morning! Hope you have a wonderful day ahead!")
        
        elif user_input in ['good night', 'night']:
            print("Bot: Good night! Sleep well and sweet dreams!")
        
        elif user_input in ['thank you', 'thanks', 'thank you!', 'thanks!']:
            print("Bot: You're welcome! Happy to help!")
        
        # Weather-related
        elif 'weather' in user_input:
            print("Bot: I don't have access to real-time weather data, but I hope it's nice where you are!")
        
        # Time-related
        elif 'time' in user_input:
            print("Bot: I don't have a clock, but time flies when you're having fun chatting!")
        
        # DecodeLabs related
        elif 'decodelabs' in user_input or 'decode labs' in user_input:
            print("Bot: DecodeLabs is an amazing place to learn AI and build real-world projects!")
        
        elif 'project' in user_input:
            print("Bot: This chatbot is Project 1 - the foundation of your AI journey!")
        
        # Feelings and emotions
        elif user_input in ['i am good', 'i am fine', 'fine', 'good']:
            print("Bot: That's great to hear! What would you like to talk about?")
        
        elif user_input in ['i am sad', 'sad', 'not good']:
            print("Bot: I'm sorry to hear that. I hope our chat can cheer you up a bit!")
        
        # Fun responses
        elif user_input in ['tell me a joke', 'joke']:
            print("Bot: Why did the AI go to school? To improve its learning algorithms! 😄")
        
        elif user_input in ['are you real', 'are you real?']:
            print("Bot: I'm as real as code can be! I exist in the digital realm.")
        
        # Empty input
        elif user_input == '':
            print("Bot: I didn't catch that. Could you please say something?")
        
        # Default response for unrecognized input
        else:
            print("Bot: I'm not sure how to respond to that. I'm still learning!")
            print("     Try saying 'help' to see what I can do.")
    
    print("\n" + "=" * 50)
    print("Chat session ended. See you next time!")
    print("=" * 50)


# Run the chatbot
if __name__ == "__main__":
    chatbot()