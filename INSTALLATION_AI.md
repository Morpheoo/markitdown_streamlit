# MarkItDown — Installation Guide (for automated agents / humans)

This file contains step-by-step commands and notes to install, run, and optionally package the local `markitdown` project on Windows (tested with Python 3.10).

---

## Prerequisites

- Windows machine
- Python 3.10 (path example: `C:\Users\chavi\AppData\Local\Programs\Python\Python310\python.exe`)
- Git (optional, for cloning/pushing)
- Internet connection to download dependencies

Notes for automated agents: use absolute paths, verify `python --version`, and run commands with the same Python executable used to install packages.

---

## Quick install (recommended: use a virtual environment)

1. Open a PowerShell terminal.
2. Clone repository (if not already present):

```powershell
git clone https://github.com/microsoft/markitdown C:\path\to\Markitdown
cd C:\path\to\Markitdown
```

3. (Recommended) create and activate a virtual environment:

```powershell
C:\Path\To\Python310\python.exe -m venv .venv
.\.venv\Scripts\Activate.ps1
```

4. Install editable local package and core dependencies:

```powershell
C:\Path\To\Python310\python.exe -m pip install -e packages/markitdown
```

5. Install Streamlit (UI):

```powershell
C:\Path\To\Python310\python.exe -m pip install streamlit
```

6. (Optional) Install PDF support (required to convert PDFs):

```powershell
C:\Path\To\Python310\python.exe -m pip install -e "packages/markitdown[pdf]"
```

7. Verify imports:

```powershell
C:\Path\To\Python310\python.exe -c "import streamlit, markitdown; print('ok')"
```

---

## Run the Streamlit web UI

From the project root:

```powershell
C:\Path\To\Python310\python.exe -m streamlit run streamlit_app.py
```

Open the printed URL (usually `http://localhost:8501`) in a browser.

If you want the server to open the browser automatically, run:

```powershell
start "" C:\Path\To\Python310\python.exe -m streamlit run streamlit_app.py
```

---

## Create a Desktop launcher (Windows) — automated steps

The repo contains a helper that was used earlier. To create a simple `.bat` and `.lnk` that launches the Streamlit app, use this PowerShell snippet (adjust paths):

```powershell
$desktop=[Environment]::GetFolderPath('Desktop')
$bat=Join-Path $desktop 'MarkItDown Streamlit.bat'
$proj='C:\path\to\Markitdown'
$py='C:\Path\To\Python310\python.exe'
$txt = @'
cd "C:\path\to\Markitdown"
start "" "C:\Path\To\Python310\python.exe" -m streamlit run "C:\path\to\Markitdown\streamlit_app.py"
'@
Set-Content -Path $bat -Value $txt -Encoding ASCII
$w=New-Object -ComObject WScript.Shell
$sc=$w.CreateShortcut((Join-Path $desktop 'MarkItDown Streamlit.lnk'))
$sc.TargetPath=$bat
$sc.WorkingDirectory=$proj
$sc.IconLocation='C:\path\to\Markitdown\markdown_markdown_logo.ico'
$sc.Save()
```

This creates `MarkItDown Streamlit.bat` and `MarkItDown Streamlit.lnk` on the current user's Desktop.

---

## Convert or tint the icon to pink (optional)

The `streamlit_app.py` includes a small Pillow-based routine to tint an existing `.ico` into a PNG and use it in the header. To create a permanent `.ico` from a PNG for Windows shortcuts, you can use Pillow in Python:

```python
from PIL import Image
img = Image.open('tinted.png')
img.save('markitdown_pink.ico')
```

Alternatively use an icon tool or online converter to create multi-size `.ico` files.

---

## Packaging and sharing the repo

- To share the repo folder: zip it and send the ZIP file.

```powershell
Compress-Archive -Path C:\path\to\Markitdown -DestinationPath C:\path\to\Markitdown.zip
```

- To share via GitHub (recommended for collaborators):

```powershell
cd C:\path\to\Markitdown
git init
git add .
git commit -m "Initial local copy"
# Create a remote repository on GitHub and add its URL, then:
git remote add origin https://github.com/YOURUSER/markitdown.git
git push -u origin main
```

Automated agents: ensure `git` credentials or tokens are supplied when pushing.

---

## Troubleshooting

- Missing optional dependencies when converting a file type: install the corresponding extras as in:

```powershell
C:\Path\To\Python310\python.exe -m pip install -e "packages/markitdown[pdf]"
```

- If `ModuleNotFoundError` occurs, check that package was installed in the same Python used to run Streamlit.

- If icons don't appear in the header, try converting the ICO to PNG and ensure the path is reachable; Streamlit serves files passed to `st.image()`.

---

## Notes for another AI (automation-friendly checklist)

1. Use absolute paths; do not rely on interactive prompts.
2. Verify `python` target and use the same executable for `pip` and `streamlit run`.
3. Install optional extras required for file types expected to be converted (pdf, docx, etc.).
4. If packaging for distribution, consider building a wheel: `python -m build` and publish to a private PyPI or share the wheel.

---

File references in this workspace:
- `streamlit_app.py` — the Streamlit UI
- `packages/markitdown` — the local markitdown package (editable install)
- `markdown_markdown_logo.ico` — your icon file used by the app

---

If you want, I can also:
- Create a GitHub repo and push this code (you must provide a remote URL and credentials), or
- Produce a zip file in the workspace ready for sharing.

Tell me which of those you prefer and I will proceed.
