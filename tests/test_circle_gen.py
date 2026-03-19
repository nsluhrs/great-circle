import numpy as np

from great_circle.circle_gen import (
    block_chunks,
    block_pad,
    cround,
    voxel_circle,
)


class TestFineCircle:
    def test_16_gen(self, capsys):
        with capsys.disabled():
            print("debug start:")
            data = voxel_circle(16)

            print(data)

    # def test_16_plot(self,capsys):
    #     data=voxel_circle(16)
    #     # plot_data(data)
    #     print(data)
    # @pytest.mark.parametrize("test_input,", [14,20,56,120,274])
    # def test_circs_match(self,test_input):
    #     expected=voxel_circle(test_input)
    #     result = voxel_circle2(test_input)
    #     assert np.array_equal(expected,result)


class TestChunkRendering:
    def test_block_padding(self, capsys):
        data = np.ones((10, 10), dtype=np.int8)
        # with capsys.disabled():
        #     print('debug:')
        padded = block_pad(data)
        assert (32, 32) == padded.shape

    def test_block_chunk(self, capsys):
        data = voxel_circle(32)
        chunks = block_chunks(data, True)
        assert len(chunks) == 9


class TestRounding:
    def test_even_round_up(self):
        assert cround(16, 0) == 32
        assert cround(43, 0) == 64

    def test_even_no_round(self):
        assert cround(64, 0) == 64

    def test_odd_no_round(self):
        assert cround(16, 1) == 16

    def test_odd_round_up(self):
        assert cround(13, 1) == 16
        assert cround(31, 1) == 48
