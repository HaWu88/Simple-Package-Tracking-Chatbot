# Package Tracking Chatbot
A simple, command line Package Tracking chatbot built in Python. This project demonstrates the core logic and user flow for a package status inquiry system, implemented within a 30 minute time constraint.

## Setup and Installtion
1. Clone/Download the Script:
    * Save chatbot.py script to a directory on your computer.
2. Run the Chatbot

## Approach
1. Design Choices
    * Goal: Build a Package Tracking chatbot with a clear and logical user flow
    * Implementation Choice: Used function in Python instead of classes to prioritize simplicity and development speed for the 30 minute timeframe
    * Core Functionality: The flow was simplified to its essence:
    `Greet User -> Inquire about Tracking Number -> Tracking Number Lookup -> Provide Status & Exit`
    * Simplification: To fit the time constraint, the project uses a mock Python dictionary as a database instead of real APIs calls or a SQL database

2. Technical Implementation
    * Language: Python
    * Structure: 
        * `get_package_status(tracking_number)`: A function that looks up a status in the mock database
        * `start_chat()`: The main function containing the conversation loop and logic flow
    * Features Implemented:
        * Greetings and exit messages
        * Logic to handle the "Yes/No" question for having a tracking number
        * Validation for tracking numbers (must be 6 digits)
        * Handling of invalid inputs or unexpected inputs with helpful error messages

3. Challenges Faced
    * Time Constraint (30 minutes): The largest challenge was simplifying my project. The full intended flowchart (which consists of escalation and email updates) had to be simplified to a minimum viable product (MVP)
    * Balancing Simplicity vs. Completeness: Deciding which features were essential for a better user experience and which could be dropped
    * Skipped Features: Order/email validation, SMS/email update opt-in, and live agent escalation were all need to be cut off for simplicity and time constraint
    * Edge Cases: Handling unexpected user input (like "maybe") and invalid tracking numbers were handled with default/fallback message 
        ```
        Package Bot: Sorry I wasn't able to understand.
        Package Bot: Do you have your tracking number?
        Package Bot: Please enter 'yes' or 'no', or enter a 6 digit tracking number (or type 'quit' to exit).
        ```
    * Readability under Pressure: Writing clear, commented code that could be easily understood under time constraint

4. Future Improvements
This project is a MVP, minimum viable product, hence here are the planned next steps to make it better:
    * Original Flowchart Coverage:
        * Implement the "No Tracking Number" path to accept an order number and email for lookup.
        * Add the logic to escalate to a live agent if the package cannot be found
        * Implement the feature to offer SMS/email updates upon a succesful lookup
    * Better UI/UX design:
        * Better input handling (i.e. catching typos like "Yes", accepting partial info, etc.)
        * Allow for multiple attempts to enter a tracking number
    * Backend Integration: 
        * Replace mock dictionary with REAL APIs such as FedEx, UPS, USPS
        * Connect to real SQL database to store and retrieve package data
    * Deployment:
        * Package the chatbot logic into a web API using a framework like Flask or Django
        * Build a modern frontend client using React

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