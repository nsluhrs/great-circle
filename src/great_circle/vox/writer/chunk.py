from typing import Literal, Optional

from kaitaistruct import ReadWriteKaitaiStruct

from great_circle.vox.vox import Vox

from .comps import gen_chunk_list
from .sizing import get_size


def gen_chunk(
    chunk_id: Literal[
        "SIZE", "XYZI", "RGBA", "nTRN", "nSHP", "nGRP", "LAYR", "MATL", "rOBJ"
    ],
    content: Optional[ReadWriteKaitaiStruct] = None,
    children: Optional[list[ReadWriteKaitaiStruct] | Vox.ChunkList] = None,
) -> Vox.Chunk:
    chunk = Vox.Chunk()
    chunk.chunk_id = chunk_id
    if content is not None:
        chunk.content = content
        content._parent = chunk
        content._check()
        chunk.content_size = get_size(content)
    else:
        chunk.content_size = 0
        chunk.content = b""
    if children is not None:
        if isinstance(children, Vox.ChunkList):
            chunk.children = children
            chunk.children._parent = chunk
            chunk.children._check()
            chunk.children_size = get_size(children)
        else:
            chunk.children = gen_chunk_list(children, chunk)
            chunk.children_size = get_size(chunk.children)
    else:
        chunk.children_size = 0
        chunk.children = []
    chunk._check()
    return chunk
