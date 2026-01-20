def test_imports():
    import numpy as np
    import pandas as pd

    assert np.__version__ is not None
    assert pd.__version__ is not None