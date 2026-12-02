"""One place that sets every seed.

Seeds Python always, and NumPy and PyTorch when they are installed. Add other libraries
here, never in an experiment script.

Note: seeding gives repeatable runs on the same machine and settings. It does not promise
bit identical results everywhere. Record what you claim in the spec.
"""

import os
import random


def set_seed(seed: int, deterministic: bool = True):
    """Seed every available library. Returns a seeded torch.Generator if torch is installed."""
    random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)

    # NumPy is optional: seed it only if it is installed.
    try:
        import numpy as np
    except ImportError:
        pass
    else:
        np.random.seed(seed)

    # PyTorch is not in this project's stack; kept so the template works for later projects.
    try:
        import torch
    except ImportError:
        return None
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)
    if deterministic:
        # must be set before the first cuBLAS call
        os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
        torch.backends.cudnn.benchmark = False
        torch.backends.cudnn.deterministic = True
        torch.use_deterministic_algorithms(True, warn_only=True)
    g = torch.Generator()
    g.manual_seed(seed)
    return g
