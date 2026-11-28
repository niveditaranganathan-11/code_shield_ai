import sys
import os

_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
_backend = os.path.join(_root, 'backend')

for _p in [_root, _backend]:
    if _p not in sys.path:
        sys.path.insert(0, _p)

from app import app  # noqa: E402
