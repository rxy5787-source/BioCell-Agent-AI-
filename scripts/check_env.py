"""Report environment without installing packages or downloading models."""
import importlib
import json
import os
import platform
import shutil
import sys


def probe():
    packages = {}
    for name in ('numpy', 'scipy', 'skimage', 'PIL', 'pytest', 'torch', 'cellpose'):
        try:
            module = importlib.import_module(name)
            packages[name] = {'version': getattr(module, '__version__', 'unknown'), 'available': True}
        except Exception as exc:
            packages[name] = {'available': False, 'error': str(exc)}
    return {'python': sys.version, 'platform': platform.platform(), 'cpu_count': os.cpu_count(), 'disk_free_bytes': shutil.disk_usage('.').free, 'nvidia_smi': bool(shutil.which('nvidia-smi')), 'packages': packages}


if __name__ == '__main__':
    print(json.dumps(probe(), indent=2))
