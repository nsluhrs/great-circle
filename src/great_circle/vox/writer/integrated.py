import numpy as np

from .chunk_content import (
    gen_nGRP_content,
    gen_nSHP_content,
    gen_nTRN_content,
    gen_RGBA_content,
    gen_SIZE_content,
    gen_XYZI_content,
)
from .chunk import gen_chunk
from .pre import gen_chunks_from_raw


class node_nums:
    count = 0

    def get(self):
        current = self.count
        self.count += 1
        return current

    def __getitem__(self, key):
        key = int(key)
        return [self.get() for k in range(key)]


def _XYZI_from_np(data: np.typing.ArrayLike):
    where = np.argwhere(data)
    chunk_data = [list(pos) + [data[pos[0], pos[1], pos[2]]] for pos in where]
    content= gen_XYZI_content(chunk_data=chunk_data)
    return gen_chunk('XYZI',content)


def from_np(raw: np.typing.ArrayLike, chunk_size=0x40):
    np_chunks, chunk_offsets = gen_chunks_from_raw(raw, chunk_size)
    nums = node_nums()
    root_id = nums.get()
    root_grp_id = nums.get()
    root_nTRN_content = gen_nTRN_content(root_id, root_grp_id)
    root_nTRN = gen_chunk("nTRN", content=root_nTRN_content)
    num_nodes = len(chunk_offsets)
    offset_trn_ids = nums[num_nodes]
    shape_node_ids = nums[num_nodes]

    root_nGRP_content = gen_nGRP_content(root_grp_id, offset_trn_ids)
    root_nGRP = gen_chunk("nGRP", content=root_nGRP_content)
    offset_trns = []
    for tnid, snid, offset in zip(offset_trn_ids, shape_node_ids, chunk_offsets):
        nTRN_content = gen_nTRN_content(tnid, snid, transform=offset)
        offset_trn = gen_chunk("nTRN", nTRN_content)
        offset_trns.append(offset_trn)
    XYZI_chunks=[]
    SIZE_chunks=[]
    for np_chunk in np_chunks:
        gen_SIZE_content(np_chunk.shape)