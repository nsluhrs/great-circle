from pathlib import Path

import pytest

from great_circle.vox.handler import (
    ChunkWrapper,
    Vox,
    VoxWrapper,
    _get_chunks_of_type,
    read_vox_file,
)

TAMMAMO_FILE = Path("tests") / "tammamo_141x106x82_1_color.vox"
THREE_CUBE_FILE = Path("tests") / "3x3x3.vox"
TAMMA_BIG_FILE = Path("tests") / "tamma_big.vox"


@pytest.fixture
def tammamo_file() -> Path:
    return TAMMAMO_FILE


@pytest.fixture
def read_file_tammamo() -> Vox:
    return read_vox_file(TAMMAMO_FILE)


@pytest.fixture
def main_chunk_tammamo(read_file_tammamo: Vox):
    return read_file_tammamo.main


@pytest.fixture
def main_chunk_tamma_big():
    return read_vox_file(TAMMA_BIG_FILE).main


@pytest.fixture
def XYZI_chunk():
    return _get_chunks_of_type(read_vox_file(TAMMAMO_FILE), "XYZI")[0]


@pytest.fixture
def big_wrapper() -> VoxWrapper:
    return VoxWrapper(TAMMA_BIG_FILE)


@pytest.mark.parametrize("sample_file", [TAMMAMO_FILE, THREE_CUBE_FILE, TAMMA_BIG_FILE])
def test_file_reader(sample_file):
    assert isinstance(read_vox_file(sample_file), Vox)


class TestChunkWrapper:
    def test_repr_main_chunk(self, main_chunk_tamma_big, capsys):
        cw = ChunkWrapper(main_chunk_tamma_big)
        # with capsys.disabled():
        #     print()
        #     print(repr(cw))

    def test_repr_xyzi_chunk(self, XYZI_chunk, capsys):
        cw = ChunkWrapper(XYZI_chunk)
        # with capsys.disabled():
        #     print()
        #     print(repr(cw))

    @pytest.mark.parametrize("chunk_type", ["nTRN", "LAYR"])
    def test_repr_various_chunk(self, read_file_tammamo, chunk_type, capsys):
        pass


class TestVoxWrapper:
    def test_get_node_ids(self, capsys):
        with capsys.disabled():
            vw = VoxWrapper(TAMMA_BIG_FILE)
            root = vw.get_chunk_by_node_id(0)
            print(root)

    def test_tree_print(self, big_wrapper: VoxWrapper, capsys):
        # with capsys.disabled():
        big_wrapper.print_scene_graph()

    def test_transform_stack_gen(self, big_wrapper: VoxWrapper, capsys):
        with capsys.disabled():
            print(big_wrapper.model_transforms)

    def test_adj_vox(self, big_wrapper: VoxWrapper):
        big_wrapper._get_adjusted_data_for_model(1)

    # def test_version(self,big_wrapper:VoxWrapper,capsys):
    #     with capsys.disabled():
    #         print()
    #         print(big_wrapper.root.version)
