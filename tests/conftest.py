import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED = os.path.join(ROOT, "plugins", "ai-driven-job-hunt", "shared")
SCRIPTS = os.path.join(ROOT, "scripts")
for path in (SHARED, SCRIPTS):
    if path not in sys.path:
        sys.path.insert(0, path)
