# FreshCheck Lite

A beginner-friendly Streamlit image-analysis demo for fruits and vegetables.

## Easy start on Windows

1. Install Python 3.11 or 3.12 from https://www.python.org/downloads/
2. Extract this ZIP file.
3. Open the extracted `FreshCheck-Lite` folder.
4. Double-click `run_windows.bat`.
5. Wait for package installation. Your browser should open automatically.

If the browser does not open, visit http://localhost:8501.

## Manual start (optional)

Open PowerShell in this folder and run:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

## What it does

- Accepts JPG, JPEG and PNG images.
- Displays the uploaded image.
- Calculates simple image brightness, colour variation and edge/texture measurements.
- Shows an illustrative visual score.

## Important limitation

This is not a trained AI model and is not a food-safety detector. It cannot reliably classify fresh versus rotten food, detect pathogens or toxins, or establish whether food is safe to eat. The score is an educational image-processing demonstration only.
