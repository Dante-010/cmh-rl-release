
# Allow both direct execution from the repository root and package imports.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
