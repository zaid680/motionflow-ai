# MotionFlow AI 🎬

**An AI-assisted creative toolkit for startup launch videos, explainers, and product demos.**

MotionFlow AI helps motion designers turn a product brief into a practical creative starting point: a creative brief, explainer script, storyboard outline, and visual-generation prompts. It is designed around a human-in-the-loop workflow: AI accelerates the first draft, while a designer owns the storytelling, art direction, accuracy, and final craft.

## What it does

- Collects a structured startup/product brief.
- Creates a creative brief, explainer script, storyboard, prompt pack, or complete launch package.
- Works out of the box with built-in templates.
- Optionally uses Anthropic's Claude API for richer, project-specific outputs.
- Exports the result as a Markdown file.

## Quick start

### 1. Install Python

Use Python 3.10 or newer: https://www.python.org/downloads/

### 2. Download the project

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/motionflow-ai.git
cd motionflow-ai
```

Or download the ZIP from GitHub and extract it.

### 3. Create a virtual environment (recommended)

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies and run

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app opens in your browser. You can use the built-in template mode without an API key.

## Optional: connect Claude

1. Get an API key from the Anthropic Console: https://console.anthropic.com/
2. Run the app and enter the key in the sidebar, or set an environment variable.

macOS / Linux:

```bash
export ANTHROPIC_API_KEY="your-api-key"
streamlit run app.py
```

Windows PowerShell:

```powershell
$env:ANTHROPIC_API_KEY="your-api-key"
streamlit run app.py
```

**Security:** Never paste API keys into source code or commit them to GitHub. If a key is accidentally exposed, revoke it and create a new one.

## Roadmap

- [x] Structured product brief
- [x] Built-in creative output templates
- [x] Optional Claude-powered generation
- [x] Markdown export
- [ ] Editable scene-by-scene storyboard cards
- [ ] Brand voice and visual identity profiles
- [ ] Reusable project templates
- [ ] Export to CSV / production handoff formats
- [ ] Community-contributed prompt and workflow library

## Project principles

1. **Human creative direction stays central.** AI output is a starting point, not finished client work.
2. **No fabricated claims.** Verify product features, metrics, and customer outcomes.
3. **Practical over flashy.** Outputs should help a designer move into production.
4. **Reusable and open.** Improve the toolkit through transparent issues, documentation, and contributions.

## Contributing

Issues, bug reports, documentation improvements, and thoughtful feature contributions are welcome. Please open an issue before starting a large change so we can discuss the approach.

## License

MIT. See [LICENSE](LICENSE).

## Disclaimer

MotionFlow AI is an independent community project and is not affiliated with Anthropic. Claude API usage may incur separate charges under your Anthropic account.
