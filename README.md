# Gemini Terminal Chat

An interactive chat box for the terminal using Google's Gemini API.

## Setup

1. Create a Gemini API key at <https://aistudio.google.com/api-keys>.
2. Install the dependency:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Set your API key. Either copy `.env.example` to `.env` and add your key:

   ```text
   GEMINI_API_KEY=your-api-key
   ```

   Or set it for the current PowerShell window:

   ```powershell
   $env:GEMINI_API_KEY = "your-api-key"
   ```

4. Start chatting:

   ```powershell
   python chat.py
   ```

The model can be changed without editing the code:

```powershell
$env:GEMINI_MODEL = "gemini-2.5-flash"
```

Inside the chat, use `/help`, `/reset`, or `/quit`.
