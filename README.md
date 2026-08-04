# FINANCE TRACKER
This project is a command line Python app for tracking income and expenses, with running balance calculations and persistent storage between sessions.

## FEATURES
- Adds income from multiple sources 
- Adds expenses by category
- View current income and expense logs
- Calculate and display the running balance
- Automatically saves and loads data between sessions
- Validates amount entries and re-prompts on invalid input 

## HOW TO RUN
Run:
'''
python finance_tracker.py
'''
Once running, choose an option from the menu to add income, add expenses, view your totals, or check your current balance.
Your data is automatically saved to data.json and reloaded to the next time you run the program.

## DESIGN NOTES
- This project was my first real build, about three months into learning to code. I came back to it after finishing certifications and refactored it into standalone functions
  using SRP and bottom up practices, so each piece could be fully understood and defended, including replacing the parts
  I'd originally leaned on AI for.
- Each function takes data it needs as parameters and returns the result, rather than relying on hidden shared state.
- Data is saved to a single JSON file immediately after every change, so a crash or early exit doesn't lose progress
  
