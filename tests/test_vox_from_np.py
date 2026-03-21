import numpy as np

import pytest
from great_circle.vox.writer.integrated import from_np, _XYZI_from_np


class TestBlockGen:
    def test_xyzi_from_np(self, chunk_data):
        _XYZI_from_np(chunk_data)
    