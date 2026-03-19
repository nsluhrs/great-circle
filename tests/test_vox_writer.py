import io
from json import loads
from pathlib import Path

import numpy as np
import pytest
from kaitaistruct import KaitaiStream

from great_circle.vox.preprocessor import gen_chunks_from_raw
from great_circle.vox.writer.chunk import gen_chunk
from great_circle.vox.writer.chunk_content import (
    gen_nGRP_content,
    gen_nSHP_content,
    gen_nTRN_content,
    gen_RGBA_content,
    gen_SIZE_content,
    gen_XYZI_content,
)
from great_circle.vox.writer.comps import (
    gen_dict_entry,
    gen_model,
    gen_string,
)
from great_circle.vox.writer.file import gen_vox
from great_circle.vox.writer.sizing import get_size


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


@pytest.fixture
def root_vox():
    sc = gen_nGRP_content(4, [64, 23, 11])
    child = gen_chunk("nGRP", content=sc)
    main = gen_chunk("MAIN", children=[child])
    return gen_vox(main)


class TestChunkGen:
    def test_chunk_values(self, chunk_data, full_array):

        chunks, offsets = gen_chunks_from_raw(full_array)
        assert np.allclose(chunk_data, chunks[0])


class TestSimpleGen:
    def test_string_gen(self):
        s = "this is a test string"
        s_obj = gen_string(s)
        assert s_obj.buffer_size == len(s)
        assert s_obj.buffer == s
        s_obj._check()

    def test_dict_entry_gen(self):
        vde = gen_dict_entry("test_key", "test_value")
        assert vde.key.buffer == "test_key"
        assert vde.value.buffer == "test_value"
        vde._check()


class Test_content_gen:
    def test_size_gen(self, chunk_data):
        sc = gen_SIZE_content([32, 123, 43])
        sc._check()

    def test_xyzi_gen(self, chunk_data):
        vox_data = [(int(x), int(y), int(z), 1) for x, y, z in np.argwhere(chunk_data)]
        xyzi = gen_XYZI_content(vox_data)
        xyzi._check()

    def test_nSHP_gen(self):
        nSHP = gen_nSHP_content(5, 3)
        nSHP._check()

    def test_model_gen(self):
        model = gen_model(4)
        model._check()

    def test_RGBA_gen(self):
        RGBA = gen_RGBA_content([[0x94, 0x53, 0x46, 0xFF]])
        RGBA._check()

    def test_GRP_gen(self):
        nGRP = gen_nGRP_content(4, [64, 23, 11])
        nGRP._check()

    def test_nTRN_gen(self):
        nTRN = gen_nTRN_content(43, 54, [12, -34, 234])
        nTRN._check()


class TestSize:
    def test_full_size(self, root_vox):
        get_size(root_vox)


class TestWriting:
    def test_nGRP_content(self):

        tc = gen_nGRP_content(34, [4, 5, 34])
        size = get_size(tc)
        bio = io.BytesIO(bytes(size))
        _io = KaitaiStream(bio)
        tc._write(_io)

    def test_Vox_File_Write(self, root_vox):
        size = get_size(root_vox)
        bio = io.BytesIO(bytes(size))
        _io = KaitaiStream(bio)
        root_vox._write(_io)


class TestVoxGen:
    def test_gen_with_content(self, chunk_data):
        sc = gen_nGRP_content(4, [64, 23, 11])
        gen_chunk("nGRP", content=sc)

    def test_gen_with_children(self, chunk_data):
        sc = gen_nGRP_content(4, [64, 23, 11])
        child = gen_chunk("nGRP", content=sc)
        gen_chunk("MAIN", children=[child])

    def test_file_gen(self, chunk_data):
        sc = gen_nGRP_content(4, [64, 23, 11])
        child = gen_chunk("nGRP", content=sc)
        main = gen_chunk("MAIN", children=[child])
        vox = gen_vox(main)
