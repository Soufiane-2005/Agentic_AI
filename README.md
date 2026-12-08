# Travel Planning Assistant

A simple Streamlit app that uses Ollama and MCP servers to help plan trips.

## 1. Install

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
ollama pull qwen3.5:4b
```

To use destination search, create `.env` with:

```env
GEOAPIFY_API_KEY=your_api_key_here
```

## 2. Start the servers

Open a PowerShell terminal for each server:

```powershell
python servers\budget.py
python servers\destination.py
python servers\calculator.py
python servers\weather.py
python servers\currency.py
```

Keep all five terminals running.

## 3. Start the app

Open one more terminal:

```powershell
.\.venv\Scripts\Activate.ps1
streamlit run app.py
```

Open the Streamlit address in your browser and select **Plan My Trip**.

Press `Ctrl+C` in each terminal to stop the app.
