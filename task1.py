
print("===== AGENT VS CHAT APP =====")

print("\n1. COMPARISON TABLE")

print("""
CHAT APP                         AI AGENT
-------------------------------------------------------
One LLM call per message         Multiple LLM calls
Gives direct answers             Performs multiple actions
No tool usage usually            Uses external tools
Simple conversation              Observe, Decide, Act
Stops after response              Repeats until task is done
""")

print("\n2. BUSINESS TASKS THAT NEED AN AI AGENT")

print("""
1. Find monthly sales, calculate totals and email the manager.
2. Search customer records, check order status and update customers.
3. Read company documents, find information and create reports.
""")

print("\n3. TASKS THAT NORMAL CHAT OR SCRIPT SOLVES BETTER")

print("""
1. Answering simple general knowledge questions.
2. Converting Celsius to Fahrenheit.
3. Sorting a list of numbers.
""")

print("\n4. REACT PATTERN")

print("""
Task: Find total sales last month and email summary to manager.

THOUGHT:
I need to find last month's sales first.

ACTION:
get_sales('November')

OBSERVATION:
Total sales = 482000

THOUGHT:
I have the sales amount. Now I need to prepare an email.

ACTION:
draft_email(
    'manager@gmail.com',
    'Monthly Sales Summary',
    'Last month total sales were 482000'
)

OBSERVATION:
Email draft created successfully.

THOUGHT:
The required work is completed.

FINAL ANSWER:
Last month's total sales were 482000.
Email draft created successfully.
""")

print("\n5. TOOLS REQUIRED")

print("""
1. get_sales()       - Get monthly sales.
2. calculate()       - Calculate totals.
3. draft_email()     - Create an email.
""")

print("\n6. RISKS OF UNLIMITED AGENTS")

print("""
1. Agents may continue running and waste money.
2. They may repeatedly call tools unnecessarily.
3. They may make incorrect decisions or actions.
4. They may expose or modify important data.
""") 