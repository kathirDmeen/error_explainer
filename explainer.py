# explainer.py
import os
import re

from errors_db import ERROR_DB

# "ModuleNotFoundError: No module named 'x'" maathiri lines-ah match pannum
ERROR_LINE_RE = re.compile(
    r"^\s*([A-Za-z_][\w.]*?(?:Error|Exception|Warning))\s*:\s*(.*)$",
    re.MULTILINE,
)


def parse_error(text):
    """Error message-la irundhu error type-um message-um edukkum."""
    matches = list(ERROR_LINE_RE.finditer(text))
    if not matches:
        return None, None

    # Traceback-la kadaisi error line thaan actual error
    last = matches[-1]
    err_type = last.group(1).split(".")[-1]   # "builtins.KeyError" -> "KeyError"
    message = last.group(2).strip()
    return err_type, message


def explain_error(text):
    """Local database-la irundhu explanation kudukkum.
    Theriyaadha error-na None return pannum."""
    err_type, message = parse_error(text)

    if err_type is None:
        return "Error type-ah kandupudikka mudiyala. Full error message-ah paste pannunga."

    info = ERROR_DB.get(err_type)
    if info is None:
        return None

    fix = info["fix"]

    # ModuleNotFoundError-la module name-ah automatic-a edukkalam
    if err_type == "ModuleNotFoundError":
        match = re.search(r"No module named '([^'.]+)", message)
        module = match.group(1) if match else "<module_name>"
        fix = fix.format(module=module)

    return (
        f"Error type : {err_type}\n"
        f"Message    : {message}\n"
        f"Artham     : {info['meaning']}\n"
        f"Kaarnam   : {info['cause']}\n"
        f"Fix        : {fix}"
    )


def explain_with_ai(text):
    """DB-la illaatha errors-ku Claude API use pannum (optional)."""
    try:
        import anthropic
    except ImportError:
        return "'anthropic' library illa. 'pip install anthropic' run pannunga."

    if not os.environ.get("ANTHROPIC_API_KEY"):
        return "ANTHROPIC_API_KEY set pannala. Terminal-la 'export ANTHROPIC_API_KEY=your_key' pannunga."

    client = anthropic.Anthropic()
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=600,
        messages=[{
            "role": "user",
            "content": (
                "Indha Python error-ah Tanglish-la simple-ah explain pannu. "
                "Format: 1) Artham 2) Kaaranam 3) Fix step-by-step.\n\n" + text
            ),
        }],
    )
    return response.content[0].text