# Package Tracking Chatbot
A simple, command line Package Tracking chatbot built in Python. This project demonstrates the core logic and user flow for a package status inquiry system, implemented within a 30 minute time constraint.

## Setup and Installation
1.  Make sure you have Python installed.
2.  Download `chatbot.py`.
3.  Run it: `python chatbot.py`

## Original Flowchart
![Flowchart](ChatBot_FlowChart.jpg)
## Simplified Flowchart
![Flowchart](Simplified_ChatBot.jpg)

## My Approach
* **Goal:** Build a Package Tracking chatbot with a clear and logical user flow
* **Why Python?:** It's what I know best
* **Why functions:** I used simple functions instead of classes to save time
* **Fake Data:** I used a Python dictionary instead of real database or API to keep it simple.

## What's inside the Code
* `get_package_status(number)`: Looks up the number in my fake "database".
* `start_chat()`: The main function that runs the conversation loop.

## What I got Working
*   The bot asks if you have a tracking number.
*   It checks if the number is 6 digits.
*   It gives a status for valid numbers or an error for invalid ones.
*   It can handle simple "yes/no" answers and let you quit.


## Challenges I Ran Into

*   **Time:** 30 minutes goes by fast! I had to skip cool features like email lookup or live agent transfer.
*   **Weird Inputs:** People don't always type "yes" or "no". I had to add a loop to ask the question again if the input was gibberish.
*   **Focus:** I had to keep reminding myself to build the simplest thing that works first.

## What I'd Add with More Time

1.  **The Real Stuff:** Connect to real APIs like USPS or UPS for actual tracking.
2.  **More Ways to Find a Package:** Let users look up packages with their order number and email.
3.  **Smarter Conversation:** Handle typos (like "yess") and more complex questions.
4.  **Make it a Web App:** Put a nice interface on it with Flask and React.

## Chatbot in Action

### Example 1: Successful Tracking
```
Package Bot: Hi! I can help you track your package.
Package Bot: Please enter your 6 digit tracking number.
You: 123456
Package Bot: Package status: In transit - Chicago - ETA: 2 days
Package Bot: Thank you for using Package Bot! Goodbye.
```

### Example 2: No Tracking Number
```
Package Bot: Hi! I can help you track your package.
Package Bot: Please enter your 6 digit tracking number.
You: hi
Package Bot: Hello! Please enter your 6 digit tracking number.
You: i dont have
Package Bot: Sorry I wasn't able to understand.
Package Bot: Do you have your tracking number?
Package Bot: Please enter 'yes' or 'no', or enter a 6 digit tracking number (or type 'quit' to exit).
You: no
Package Bot: No problem! At this time I can only track with a tracking number.
Package Bot: Please come back once you have it. Goodbye!
```

### Example 3: Invalid Input
```
Package Bot: Hi! I can help you track your package.
Package Bot: Please enter your 6 digit tracking number.
You: hello
Package Bot: Hello! Please enter your 6 digit tracking number.
You: 12345678
Package Bot: Sorry I wasn't able to understand.
Package Bot: Do you have your tracking number?
Package Bot: Please enter 'yes' or 'no', or enter a 6 digit tracking number (or type 'quit' to exit).
You: quit
Package Bot: Thank you for using Package Bot! Goodbye.
```

### Example 4: Tracking Number not found
```
Package Bot: Hi! I can help you track your package.
Package Bot: Please enter your 6 digit tracking number.
You: 444444 
Package Bot: Sorry, tracking number not found.
Package Bot: Thank you for using Package Bot! Goodbye.
```

### Example 5: Unexpected Input
```
Package Bot: Hi! I can help you track your package.
Package Bot: Please enter your 6 digit tracking number.
You: what!
Package Bot: Sorry I wasn't able to understand.
Package Bot: Do you have your tracking number?
Package Bot: Please enter 'yes' or 'no', or enter a 6 digit tracking number (or type 'quit' to exit).
You: what you talking about
Package Bot: Sorry I wasn't able to understand.
Package Bot: Do you have your tracking number?
Package Bot: Please enter 'yes' or 'no', or enter a 6 digit tracking number (or type 'quit' to exit).
You: ...
Package Bot: Sorry I wasn't able to understand.
Package Bot: Do you have your tracking number?
Package Bot: Please enter 'yes' or 'no', or enter a 6 digit tracking number (or type 'quit' to exit).
You: yesss
Package Bot: Sorry I wasn't able to understand.
Package Bot: Do you have your tracking number?
Package Bot: Please enter 'yes' or 'no', or enter a 6 digit tracking number (or type 'quit' to exit).
You: yes
Package Bot: Great! Please enter your 6 digit tracking number.
You: i dont have
Package Bot: Sorry I wasn't able to understand.
Package Bot: Do you have your tracking number?
Package Bot: Please enter 'yes' or 'no', or enter a 6 digit tracking number (or type 'quit' to exit).
You: no 
Package Bot: No problem! At this time I can only track with a tracking number.
Package Bot: Please come back once you have it. Goodbye!
```