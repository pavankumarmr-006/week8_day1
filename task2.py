
import ast
import operator
import inspect

# Mock sales database
sales_data = {
    "January": 350000,
    "February": 420000,
    "March": 482000,
    "November": 482000
}


# TOOL 1: Get sales
def get_sales(month):
    return sales_data.get(month, "Sales data not found")


# TOOL 2: Search knowledge base
def search_kb(query):
    return "Knowledge base result for: " + query


# TOOL 3: Safe calculator (without eval)
def calculate(expression):

    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv
    }

    def solve(node):

        if isinstance(node, ast.Constant):
            if type(node.value) in (int, float):
                return node.value

        elif isinstance(node, ast.BinOp):
            op = operators.get(type(node.op))

            if op is None:
                raise ValueError("Operator not allowed")

            return op(solve(node.left), solve(node.right))

        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.USub):
                return -solve(node.operand)

        raise ValueError("Invalid expression")

    tree = ast.parse(expression, mode="eval")
    return solve(tree.body)


# TOOL 4: Draft email
def draft_email(to, subject, body):
    return {
        "to": to,
        "subject": subject,
        "body": body,
        "status": "Draft created successfully"
    }


# TOOL REGISTRY
tools = {
    "get_sales": get_sales,
    "search_kb": search_kb,
    "calculate": calculate,
    "draft_email": draft_email
}


# STOPPING CONDITIONS
MAX_ITERATIONS = 15
FINAL_ANSWER = "Final Answer"
ERROR_STOP = "error"


# Execute tool
def execute_tool(name, args):

    if name not in tools:
        raise ValueError("Error: unknown tool")

    function = tools[name]

    if not isinstance(args, dict):
        raise ValueError("Arguments must be a dictionary")

    required = inspect.signature(function).parameters

    for parameter in required:
        if parameter not in args:
            raise ValueError("Error: missing argument: " + parameter)

    return function(**args)


# Create tool descriptions for LLM
def tool_descriptions():

    descriptions = []

    for name, function in tools.items():

        parameters = inspect.signature(function).parameters

        descriptions.append({
            "name": name,
            "description": function.__doc__ or name,
            "parameters": {
                "type": "object",
                "properties": {
                    p: {"type": "string"} for p in parameters
                },
                "required": list(parameters)
            }
        })

    return descriptions


# TEST EVERY TOOL
if __name__ == "__main__":

    print("===== TOOL REGISTRY TEST =====")

    print("\n1. Get Sales:")
    print(execute_tool("get_sales", {"month": "March"}))

    print("\n2. Search Knowledge Base:")
    print(execute_tool("search_kb", {"query": "Company policy"}))

    print("\n3. Calculator:")
    print(execute_tool("calculate", {"expression": "100*0.12"}))

    print("\n4. Draft Email:")
    print(execute_tool("draft_email", {
        "to": "manager@gmail.com",
        "subject": "Sales Report",
        "body": "March sales were 482000"
    }))

    print("\n5. Tool Descriptions:")
    print(tool_descriptions())

    print("\n6. Unknown Tool Test:")

    try:
        execute_tool("delete_everything", {})
    except Exception as e:
        print(e)
