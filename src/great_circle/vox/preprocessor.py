import itertools

import numpy as np


def gen_chunks_from_raw(raw: np.typing.ArrayLike, chunk_size=0x20):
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
