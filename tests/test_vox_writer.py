from great_circle.vox.vox import Vox
from great_circle.vox.writer import (
    gen_SIZE_content,
    gen_XYZI_content,
    gen_chunks_from_raw,
    gen_model,
    gen_dict,
    gen_dict_entry,
    gen_nGRP_content,
    gen_nSHP_content,
    gen_nTRN_content,
    gen_RGBA_content,
    gen_string,
    gen_vox_from_block_chunks,
    check_size,
    get_size,
    gen_chunk,
)

import numpy as np
import pytest
from pathlib import Path
from json import loads
import io
from kaitaistruct import KaitaiStream


# from kaitaistruct
@pytest.fixture
def full_chunks():
    data = loads(Path("tests/chunk_data_sample.json").read_text())
    return [np.array(c) for c in data]


@pytest.fixture
def chunk_data(full_chunks):
    return full_chunks[0]


@pytest.fixture
def offset_vals():
    return loads(Path("tests/offset_data_sample.json").read_text())


@pytest.fixture
def full_array():
    return np.load("tests/raw_shelled.npy", allow_pickle=True)


class TestChunkGen:
    def test_chunk_values(self, chunk_data, full_array):
        chunks, offsets = gen_chunks_from_raw(full_array)
        assert np.allclose(chunk_data, chunks[0])

class TestSimpleGen:
    def test_string_gen(self):
        s='this is a test string'
        s_obj=gen_string(s)
        assert s_obj.buffer_size==len(s)
        assert s_obj.buffer == s
        s_obj._check()
        
    def test_dict_entry_gen(self):
        vde = gen_dict_entry('test_key','test_value')
        assert vde.key.buffer=='test_key'
        assert vde.value.buffer=='test_value'
        vde._check()

class Test_content_gen:
    def test_size_gen(self, chunk_data):
        sc = gen_SIZE_content(chunk_data)
        sc._check()
        

    def test_xyzi_gen(self, chunk_data):
        xyzi = gen_XYZI_content(chunk_data, i=1)
        xyzi._check()
    def test_nSHP_gen(self):
        nSHP=gen_nSHP_content(5,3)
        nSHP._check()

    def test_model_gen(self):
        model = gen_model(4)
        model._check()

    def test_RGBA_gen(self):
        RGBA = gen_RGBA_content([[0x94,0x53,0x46,0xFF]])
        RGBA._check()
    
    def test_GRP_gen(self):
        nGRP=gen_nGRP_content(4,[64,23,11])
        nGRP._check()
    
    def test_nTRN_gen(self):
        nTRN=gen_nTRN_content(43,54,[12,-34,234])
        nTRN._check()
class TestWriting:
    def test_nGRP_content(self):
        
        tc=gen_nGRP_content(34,[4,5,34])
        tc._write()

class TestVoxChunkGen:
    def test_gen_with_content(self,chunk_data):
        sc=gen_nGRP_content(4,[64,23,11])
        gen_chunk('nGRP',content=sc)
    
    def test_gen_with_children(self,chunk_data):
        sc=gen_nGRP_content(4,[64,23,11])
        child = gen_chunk('nGRP',content=sc)
        gen_chunk('MAIN',children=[child])