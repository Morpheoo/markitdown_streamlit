# Install MarkItDown Streamlit

This guide is for an AI assistant or automation agent installing this repository on a Windows PC.

## Goal

Run the Streamlit app using the repository's local MarkItDown source code, without hardcoding user-specific paths and without depending on a global Python package named `markitdown`.

## Requirements

- Windows.
- Python 3.10 or newer available as `py -3` or `python`.
- Internet access for the first run, because Python dependencies are installed from PyPI.
- A local clone of this repository.

## Quick Start

1. Clone the repository:

   ```powershell
   git clone https://github.com/Morpheoo/markitdown_streamlit.git
   cd markitdown_streamlit
   ```

2. Run the launcher:

   ```powershell
   .\MarkItDown Streamlit.bat
   ```

3. Open the app:

   ```text
   http://localhost:8501
   ```

## What The Launcher Does

`MarkItDown Streamlit.bat` is intentionally portable. It uses `%~dp0` to resolve the directory where the batch file lives.

On first run it:

1. Creates `.venv` inside the repository if it does not exist.
2. Uses the `.venv` Python executable.
3. Checks whether `streamlit` and `MarkItDown` can be imported.
4. Installs dependencies if needed:

   ```powershell
   .\.venv\Scripts\python.exe -m pip install --upgrade pip
   .\.venv\Scripts\python.exe -m pip install streamlit -e ".\packages\markitdown[all]"
   ```

5. Starts Streamlit on port `8501`.

## Important Source Rule

Do not install or import MarkItDown from a global Python environment for this app.

The app must use the local source code here:

```text
packages\markitdown\src
```

`streamlit_app.py` prepends that local `src` path to `sys.path` before importing:

```python
from markitdown import MarkItDown
```

This prevents the common error:

```text
ImportError: cannot import name 'MarkItDown' from 'markitdown' (unknown location)
```

## Troubleshooting

### ImportError: cannot import name 'MarkItDown'

Likely cause: Streamlit is running with the wrong Python process, usually a global Python instead of `.venv`.

Fix:

1. Close old Streamlit or Python windows.
2. Stop any process using port `8501`.
3. Run the launcher again:

   ```powershell
   .\MarkItDown Streamlit.bat
   ```

Optional check:

```powershell
.\.venv\Scripts\python.exe -c "import markitdown; from markitdown import MarkItDown; print(markitdown.__file__)"
```

Expected output should point inside:

```text
packages\markitdown\src\markitdown\__init__.py
```

### Port 8501 Is Already In Use

Find the process:

```powershell
netstat -ano | findstr :8501
```

Then stop the process by PID if it belongs to an old Streamlit session:

```powershell
Stop-Process -Id <PID> -Force
```

Run the launcher again.

### Dependency Installation Fails

Check that:

- Python 3.10 or newer is installed.
- Internet access is available.
- The terminal can reach PyPI.

Then rerun:

```powershell
.\MarkItDown Streamlit.bat
```

## Do Not Hardcode Paths

Avoid paths like:

```text
C:\Users\some_user\...
```

Use paths relative to the repository root or the launcher directory. The current launcher already does this.

