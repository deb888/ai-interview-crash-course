"""Agents: a deterministic ReAct loop with tools and a step cap.

Stdlib only. Run: python3 demo.py
The "model" here is a rule-based decider so the demo runs offline;
in production the decider is an LLM. The loop, tools and guards
are the same shape.
"""
import re

MAX_STEPS = 6


def tool_search_docs(query):
    """Fake retriever: returns the refund policy chunk."""
    docs = {"refund": "Refunds are allowed within 30 days of purchase.",
            "delivery": "Delivery takes 3 to 5 business days."}
    for key, text in docs.items():
        if key in query.lower():
            return text
    return "No relevant document found."


def tool_calculator(expression):
    """Only allow plain arithmetic — never eval() raw model text."""
    if not re.fullmatch(r"[0-9+\-*/(). ]+", expression):
        return "Error: expression contains disallowed characters."
    try:
        return str(eval(expression, {"__builtins__": {}}))
    except Exception as exc:
        return f"Error: {exc}"


TOOLS = {"search_docs": tool_search_docs, "calculator": tool_calculator}


def decide(question, observation):
    """Rule-based stand-in for the LLM's 'thought -> action' step."""
    if "refund" in question.lower() and observation is None:
        return ("search_docs", "refund policy")
    if observation and "30 days" in observation:
        return ("calculator", "30 - 5")
    return ("final", None)


def run_agent(question):
    """ReAct loop: thought -> action -> observation, capped at MAX_STEPS."""
    trace = []
    observation = None
    for step in range(1, MAX_STEPS + 1):
        action, arg = decide(question, observation)
        if action == "final":
            answer = ("Refund window is 30 days; 5 days already used, "
                      f"so {observation} days remain." if observation else
                      "I could not find the answer in the documents.")
            trace.append((step, "final", answer))
            return answer, trace
        if action not in TOOLS:
            trace.append((step, "blocked", f"unknown tool: {action}"))
            return "Stopped: model requested an unknown tool.", trace
        observation = TOOLS[action](arg)
        trace.append((step, action, f"{arg} -> {observation}"))
    return "Stopped: step cap reached.", trace


if __name__ == "__main__":
    answer, trace = run_agent("How many refund days do I have left if 5 passed?")
    for step, action, detail in trace:
        print(f"step {step} [{action}] {detail}")
    print("ANSWER:", answer)
    assert "25" in answer, answer
    assert len(trace) <= MAX_STEPS
    assert tool_calculator("2 + 3 * 4") == "14"
    assert "disallowed" in tool_calculator("__import__('os')")
    print("All asserts passed.")
