
import json
from task3 import run_agent

STATE_FILE = "agent_state.json"


def save_state(state):
    with open(STATE_FILE, "w") as file:
        json.dump(state, file, indent=4)
    print("\nState saved successfully.")


def load_state():
    with open(STATE_FILE, "r") as file:
        state = json.load(file)
    print("\nState loaded successfully.")
    return state


def show_summary(state):
    print("\n===== SUMMARY TABLE =====")
    print("Step | Tool | Duration | Tokens")

    for i, message in enumerate(state.get("messages", []), 1):
        if message.get("role") == "tool":
            print(i, "| Tool result | N/A | N/A")

    print("Total Steps:", state.get("steps", 0))
    print("Tokens Used:", state.get("tokens_used", 0))
    print("Status:", state.get("status"))


if __name__ == "__main__":

    print("===== RUN 1: SUCCESSFUL TASK =====")

    result1 = run_agent(
        "What were total sales in March, and what is 12% of that?"
    )

    print("\nFINAL STATE OF RUN 1:")
    print(json.dumps(result1, indent=4))

    save_state(result1)

    loaded_state = load_state()

    print("\nRELOADED STATE:")
    print(json.dumps(loaded_state, indent=4))

    show_summary(result1)

    print("\n===== RUN 2: ITERATION LIMIT =====")

    result2 = run_agent(
        "Find information that cannot be obtained from the available tools.",
        force_limit=True
    )

    print("\nFINAL STATE OF RUN 2:")
    print(json.dumps(result2, indent=4))

    save_state(result2)
    show_summary(result2)
