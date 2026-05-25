import sys
import subprocess
from pathlib import Path

def main():
    app_path = Path(__file__).parent / "app.py"
    subprocess.run(["streamlit", "run", str(app_path), "--server.port=8501", "--browser.gatherUsageStats=false"])

if __name__ == "__main__":
    main()
