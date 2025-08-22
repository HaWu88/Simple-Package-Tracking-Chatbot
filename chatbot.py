#!/usr/bin/env python3

def get_package_status(tracking_num, packages):
    """
    Look up the tracking number in the package database and 
    returns a status message
    """
    if tracking_num in packages:
        return f"Package status: {packages[tracking_num]}"
    else:
        return "Sorry, tracking number not found."
    
def start_chat():
    """
    Main ChatBot loop for handling user input
    """
    # Mock database for packages
    packages = {
        "123456": "In transit - Chicago - ETA: 2 days",
        "789012": "Out for delivery - New York - ETA: Today",
        "345678": "Delivered - Front door - Yesterday"
    }

    print("Package Bot: Hi! I can help you track your package.")
    print("Package Bot: Please enter your 6 digit tracking number.")

    while True:
        user_input = input("You: ").strip().lower()

        # Exit Commands
        if user_input in ["quit", "exit", "bye", "goodbye"]:
            print("Package Bot: Thank you for using Package Bot! Goodbye.")
            break

        # Greetings 
        elif user_input in ["hi", "hello", "hey"]:
            print("Package Bot: Hello! Please enter your 6 digit tracking number.")
        
        # No - Do Not Have Tracking Number
        elif user_input in ["no", "n"]:
            print("Package Bot: No problem! At this time I can only track with a tracking number.")
            print("Package Bot: Please come back once you have it. Goodbye!")
            break

        # Yes - Have Tracking Number
        elif user_input in ["yes", "y"]:
            print("Package Bot: Great! Please enter your 6 digit tracking number.")

        # Tracking Number Validation
        elif user_input.isdigit() and len(user_input) == 6:
            print("Package Bot:", get_package_status(user_input, packages))
            print("Package Bot: Thank you for using Package Bot! Goodbye.")
            break

        # Edge Case: Invalid Input - Including all other edge cases as well due to time constraint
        else:
            print("Package Bot: Sorry I wasn't able to understand.")
            print("Package Bot: Do you have your tracking number?")
            print("Package Bot: Please enter 'yes' or 'no', or enter a 6 digit tracking number (or type 'quit' to exit).")

if __name__ == "__main__":
    start_chat()