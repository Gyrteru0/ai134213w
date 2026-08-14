import os
import random
import sys

import numpy as np
import pytest
import torch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def set_seed(seed=0):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


@pytest.fixture(autouse=True)
def _seed():
    set_seed(0)
    torch.set_default_dtype(torch.float32)   # deliberately NOT float64:
    # guards against the upstream dtype bug (v6 §2.14) leaking back in.
    yield
