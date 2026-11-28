# 🐍 Python Error Explainer

Python error message-ah paste pannunga, adhoda **artham**, **kaaranam**, **fix** Tanglish-la kidaikkum.

## ✨ Features

- 100+ common Python errors-ku local explanation (internet thevai illa)
- Traceback-la irundhu error type-ah automatic-a kandupudikkum
- `ModuleNotFoundError`-la missing module name-ah automatic-a edukkum
- DB-la illaatha errors-ku Claude AI fallback (optional)
- Simple terminal interface

## 📸 Sample Output

```
Error type : ZeroDivisionError
Message    : division by zero
Artham     : Zero-va vechu divide panniteenga.
Kaaranam   : Divisor 0 aaga irukku.
Fix        : Divide panradhuku munnadi 'if divisor != 0' check pannunga.
```

## 📁 Project Structure

```
error_explainer/
├── main.py              # Terminal input/output
├── explainer.py         # Error parse panni explanation kudukkum logic
├── errors_db.py         # Error details (data mattum)
├── requirements.txt     # Libraries list
├── tests/
│   └── test_explainer.py
├── .gitignore
└── README.md
```

## ⚙️ Setup

**Requirements:** Python 3.8+

```bash
# 1. Project folder-ku poonga
cd error_explainer

# 2. Virtual environment create pannunga (recommended)
python -m venv venv

# 3. Activate pannunga
# Windows (PowerShell):
.\venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. Libraries install pannunga
pip install -r requirements.txt
```

## 🚀 Usage

```bash
python main.py
```

1. Error message-ah paste pannunga.
2. Empty line-la Enter press pannunga.
3. Explanation kaattum.
4. Exit panna `q` type panni Enter press pannunga.

## 🤖 AI Fallback (Optional)

DB-la illaatha errors-ku Claude AI use aagum. Idhukku API key venum:

```bash
# Windows (PowerShell)
$env:ANTHROPIC_API_KEY="your_api_key_here"

# Mac/Linux
export ANTHROPIC_API_KEY="your_api_key_here"
```

API key illaamaiyum, DB-la irukura errors nalla work aagum.

## ➕ New Error Add Pannradhu

`errors_db.py`-la `ERROR_DB` dictionary-kulla puthu entry add pannunga:

```python
"RecursionError": {
    "meaning": "Function thannaiye thirumba thirumba call panniteenga.",
    "cause": "Base case illa, infinite recursion.",
    "fix": "Recursion-ku stop condition (base case) add pannunga.",
},
```

## 🧪 Tests

```bash
python -m pytest
```

## 🗺️ Roadmap

- [ ] Tamil-la full output
- [ ] Web version (Flask/Streamlit)
- [ ] Error history save pannradhu
- [ ] Command-line argument support (`python main.py "error text"`)

## 🤝 Contributing

Puthu error entries add panna pull request anuppunga.

## 📄 License

MIT