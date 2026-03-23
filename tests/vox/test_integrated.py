

import numpy as np

import pytest
from great_circle.vox.writer.integrated import vox_from_np,write_vox
from great_circle.vox.writer.pre import XYZI_from_np

class TestBlockGen:
    def test_xyzi_from_np(self, chunk_data):
        XYZI_from_np(chunk_data)

class TestVoxGen:
    def test_full_vox_gen(self,full_array):
        data = vox_from_np(full_array)
    def test_vox_write(self,full_array):
        write_vox(vox_from_np(full_array),'output.vox')
