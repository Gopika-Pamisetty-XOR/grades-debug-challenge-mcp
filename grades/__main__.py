# from .cli import main

# raise SystemExit(main())
import sys
from pathlib import Path

if __package__:
    from .cli import main
else:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from t13_e02_grades.cli import main

raise SystemExit(main())
