"""Runner-local smoke deployment, not a persistent server deployment."""
from pathlib import Path
import runpy
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
runpy.run_path(str(Path(__file__).resolve().parents[1] / "tests/test_integration.py"))["test_http_health"]()
print("Runner-local HTTP smoke check passed; process stopped")
