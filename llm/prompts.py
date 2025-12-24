def summarize_prompt(text: str) -> str:
    return f"""
Summarize the following text in simple and clear language:

{text}
"""


def explain_code_prompt(code: str, spec: str) -> str:
    return f"""
You are a backend API expert.

Explain the following code and API specification.
Also suggest possible edge cases.

Code:
{code}

Specification:
{spec}
"""
