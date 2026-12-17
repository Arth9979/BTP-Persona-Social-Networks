"""Shim: the single maintained copy is benchmarks/data_utils.py (the former per-folder copies were removed)."""
import importlib.util
import os

_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'benchmarks', 'data_utils.py')
_spec = importlib.util.spec_from_file_location('_snem_data_utils', _path)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
globals().update({k: v for k, v in vars(_mod).items() if not k.startswith('__')})
