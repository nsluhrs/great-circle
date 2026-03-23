import pytest

from great_circle.vox.writer.sizing import get_size, check_size
from great_circle.vox.writer.comps import gen_dict
from great_circle.vox.writer.chunk_content import (
    gen_nTRN_content,
    gen_nSHP_content,
    gen_RGBA_content,
    gen_SIZE_content,
    gen_XYZI_content,
)


@pytest.fixture
def sample_dict():
    d = gen_dict({"test": "abcdefg"})
    d._check()
    return d


class TestCompSizing:
    def test_dict_sizing(self, sample_dict):

        a = get_size(sample_dict)
        assert a == check_size(sample_dict)


sample_chunk_contents = [
    gen_nTRN_content(0, 1, [4, 67, 34]),
    gen_nSHP_content(23, 465),
    gen_XYZI_content([[0, 2, 3, 10],[0, 32, 3, 1]]),
    gen_RGBA_content([[43, 23, 53, 54], [43, 23, 146, 54]]),
    gen_SIZE_content([1, 54, 23]),
]

# chunk_testing_inputs = [(gen_nTRN_content(0, 1, [4, 3, 63]))]


class TestChunkSizing:
    @pytest.mark.parametrize(
        "contents", sample_chunk_contents
    )
    def test_content_sizes(self, contents):
        contents._check()
        assert get_size(contents) == check_size(contents)

    def test_nTRN_chunk_size(self):
        a = get_size(gen_nTRN_content(0, 1))
        assert a == check_size(sample_dict)

    def test_nSHP_chunk_size(self):
        a = get_size(gen_nSHP_content(23, 125))
        assert a > 0
