import itertools

import numpy as np

from .chunk import gen_chunk
from .chunk_content import gen_XYZI_content


def gen_chunks_from_raw(raw: np.typing.ArrayLike, chunk_size=0x40):
    chunk_size = chunk_size
    chunk_dims = [int(np.ceil(s / chunk_size)) for s in raw.shape]
    chunk_dims
    chunks = []
    sx, sy, sz = raw.shape
    chunk_offsets = []
    for ii, ij, ik in itertools.product(
        range(chunk_dims[0]), range(chunk_dims[1]), range(chunk_dims[2])
    ):
        if np.any(
            raw[
                ii * chunk_size : min((ii + 1) * chunk_size, sx),
                ij * chunk_size : min((ij + 1) * chunk_size, sy),
                ik * chunk_size : min((ik + 1) * chunk_size, sz),
            ]
        ):
            chunk_offsets.append((ii * chunk_size, ij * chunk_size, ik * chunk_size))

            chunks.append(
                raw[
                    ii * chunk_size : min((ii + 1) * chunk_size, sx),
                    ij * chunk_size : min((ij + 1) * chunk_size, sy),
                    ik * chunk_size : min((ik + 1) * chunk_size, sz),
                ]
            )
    return chunks, chunk_offsets


def XYZI_from_np(data: np.typing.ArrayLike):
    where = np.argwhere(data)
    chunk_data = [list(pos) + [data[pos[0], pos[1], pos[2]]] for pos in where]
    content = gen_XYZI_content(chunk_data=chunk_data)
    return gen_chunk("XYZI", content)
