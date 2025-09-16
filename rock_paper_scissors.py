import random

# Choices
choices = {'r': 'Rock 🪨', 'p': 'Paper 📄', 's': 'Scissors ✂️'}

def user_win(user, computer):
    return (user == "r" and computer == "s") or \
           (user == "s" and computer == "p") or \
           (user == "p" and computer == "r")

def rpc_game():
    print("----------------------------------------")
    print("\n🎮 Welcome to Rock, Paper, Scissors! 🎮")
    print("----------------------------------------")
    
    while True:
        user = input("Enter your choice (r/p/s) or 'q' to quit: ").lower()
        
        if user == 'q':
            print("Thanks for playing! 👋")
            break
        
        if user not in choices:
            print("❌ Invalid choice! Please enter r, p, or s.")
            continue
        
        computer = random.choice(list(choices.keys()))
        
        print(f"\nYou chose: {choices[user]}")
        print(f"Computer chose: {choices[computer]}")
        
        if user == computer:
            print("🤝 It's a Draw!\n")
        elif user_win(user, computer):
            print("🎉 You Win! Congratulations!\n")
        else:
            print("😢 You Lose! Try Again!\n")

# Start the game
rpc_game()
