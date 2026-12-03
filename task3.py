
import os
import json
import time
from dotenv import load_dotenv
from google import genai
from task2 import execute_tool, tool_descriptions

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODELS = ["gemini-3.8-flash", "gemini-3.5-flash-lite"]
MAX_ITERATIONS = 15


def ask_gemini(messages):
    prompt = f"""
You are an AI agent.

Available tools:
{tool_descriptions()}

Reply only in JSON.

Tool call format:
{{"thought":"reason","action":"tool_name","action_input":{{"month":"March"}}}}

Final answer format:
{{"final_answer":"answer"}}

Use tools to solve the task.
Conversation: {json.dumps(messages)}
"""

    for model in MODELS:
        for attempt in range(2):
            try:
                response = client.models.generate_content(
                    model=model,
                    contents=prompt
                )
                text = response.text.replace("```json", "").replace("```", "").strip()
                return json.loads(text)

            except Exception as e:
                print(f"{model} attempt {attempt + 1} failed: {e}")
                time.sleep(3)

    raise Exception("All Gemini models failed. Try again later.")


def run_agent(goal, force_limit=False):
    messages = [{"role": "user", "content": goal}]

    for step in range(1, MAX_ITERATIONS + 1):
        print(f"\nStep {step}")

        if force_limit:
            action = "search_kb"
            inputs = {"query": "Unavailable information"}
            observation = execute_tool(action, inputs)
            print("Action:", action)
            print("Observation:", observation)
            continue

        try:
            answer = ask_gemini(messages)
        except Exception as e:
            print("Agent error:", e)
            return {
                "goal": goal,
                "steps": step,
                "tokens_used": 0,
                "status": "api_error"
            }

        if "final_answer" in answer:
            print("Final Answer:", answer["final_answer"])
            return {
                "goal": goal,
                "steps": step,
                "tokens_used": 0,
                "status": "completed"
            }

        action = answer.get("action")
        inputs = answer.get("action_input", {})

        if not action:
            print("No action provided.")
            break

        print("Thought:", answer.get("thought"))
        print("Action:", action)

        observation = execute_tool(action, inputs)
        print("Observation:", observation)

        messages.append({"role": "assistant", "content": json.dumps(answer)})
        messages.append({"role": "tool", "content": str(observation)})

    status = "iteration_limit" if force_limit else "stopped"

    print("\nAgent stopped.")

    return {
        "goal": goal,
        "steps": MAX_ITERATIONS if force_limit else step,
        "tokens_used": 0,
        "status": status
    }


if __name__ == "__main__":

    print("\nTEST 1: SALES CALCULATION")
    print(run_agent("Find March sales and calculate 12% of sales."))

    print("\nTEST 2: ITERATION LIMIT")
    print(run_agent("Find unavailable information.", force_limit=True))
