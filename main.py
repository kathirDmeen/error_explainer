# main.py
from explainer import explain_error, explain_with_ai


def read_input():
    """Multi-line error paste pannalam. Empty line vandha input mudinchudhu."""
    print("\nError message-ah paste pannunga (mudinchadhum empty line-la Enter):")
    lines = []
    while True:
        line = input()
        if not lines and line.strip().lower() == "q":
            return "q"
        if line.strip() == "":
            if lines:
                break
            continue
        lines.append(line)
    return "\n".join(lines)


def main():
    print("=== Python Error Explainer ===")
    print("Exit panna 'q' type pannunga.")

    while True:
        text = read_input()
        if text == "q":
            print("poituvarean")
            break

        result = explain_error(text)
        if result is None:
            print("\nLocal DB-la ila. AI-kitta kekkuren...")
            result = explain_with_ai(text)

        print("\n" + "-" * 40)
        print(result)
        print("-" * 40)


if __name__ == "__main__":
    main()