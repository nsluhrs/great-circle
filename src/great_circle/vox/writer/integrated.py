import io
from pathlib import Path

import numpy as np
from kaitaistruct import KaitaiStream

from ..vox import Vox
from .chunk import gen_chunk
from .chunk_content import (
    gen_nGRP_content,
    gen_nSHP_content,
    gen_nTRN_content,
    gen_RGBA_content,
    gen_SIZE_content,
)
from .file import gen_vox
from .pre import XYZI_from_np, gen_chunks_from_raw
from .sizing import get_size


class _node_nums:
    count = 0

    def get(self):
        current = self.count
        self.count += 1
        return current

    def __getitem__(self, key):
        key = int(key)
        return [self.get() for k in range(key)]


def vox_from_np(raw: np.typing.ArrayLike, chunk_size=0x40):
    np_chunks, chunk_offsets = gen_chunks_from_raw(raw, chunk_size)

    chunk_list = []
    for np_chunk in np_chunks:
        chunk_list.append(gen_chunk("SIZE", gen_SIZE_content(np_chunk.shape)))
        chunk_list.append(XYZI_from_np(np_chunk))
    chunk_list.append(
        gen_chunk("RGBA", gen_RGBA_content([[0, 0, 0, 0], [0, 0, 255, 0]]))
    )
    # generate transformations
    nums = _node_nums()
    root_id = nums.get()
    root_grp_id = nums.get()
    root_nTRN_content = gen_nTRN_content(root_id, root_grp_id)
    root_nTRN = gen_chunk("nTRN", content=root_nTRN_content)
    num_nodes = len(chunk_offsets)
    offset_trn_ids = nums[num_nodes]
    shape_node_ids = nums[num_nodes]

    root_nGRP_content = gen_nGRP_content(root_grp_id, offset_trn_ids)
    root_nGRP = gen_chunk("nGRP", content=root_nGRP_content)
    for model_id, (tnid, snid, offset) in enumerate(
        zip(offset_trn_ids, shape_node_ids, chunk_offsets)
    ):
        nTRN_content = gen_nTRN_content(tnid, snid, transform=offset)
        offset_trn = gen_chunk("nTRN", nTRN_content)
        chunk_list.append(offset_trn)
        shp_chunk = gen_chunk("nSHP", gen_nSHP_content(snid, model_id=model_id))
        chunk_list.append(shp_chunk)
    chunk_list += [root_nTRN, root_nGRP]

    main = gen_chunk("MAIN", children=chunk_list)
    vox = gen_vox(main)
    return vox


def write_vox(vox_obj: Vox, file_path):
    size = get_size(vox_obj)
    _io = KaitaiStream(io.BytesIO(bytes(size)))
    # with open(file_path,'wb') as fp:
    # _io = KaitaiStream(_io)
    vox_obj._write(_io)
    Path(file_path).write_bytes(_io._io.getvalue())
