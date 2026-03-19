import io
import itertools
import warnings

import numpy as np
from kaitaistruct import KaitaiStream, ReadWriteKaitaiStruct

from great_circle.vox.vox import Vox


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


def gen_vox_from_block_chunks(chunks, chunk_offsets):

    pass


def gen_chunk_tree_from_offsets(chunk_offsets):
    pass


def gen_chunk(
    chunk_id: str,
    content: None | ReadWriteKaitaiStruct = None,
    children: None | list[ReadWriteKaitaiStruct] | Vox.ChunkList = None,
):
    chunk = Vox.Chunk()
    chunk.chunk_id = chunk_id
    if content is not None:
        chunk.content = content
        content._parent = chunk
        content._check()
        chunk.content_size = check_size(content)
    else:
        chunk.content_size = 0
        chunk.content = ""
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


def gen_chunk_list(chunks: list[ReadWriteKaitaiStruct], parent=None):
    chunk_list = Vox.ChunkList()
    chunk_list.chunks = chunks

    for chunk in chunks:
        chunk._parent = chunk_list
        chunk._check()
    chunk_list._parent = parent
    chunk_list._check()
    return chunk_list


def gen_string(string_buffer: str, parent: None | ReadWriteKaitaiStruct = None):
    st = Vox.String()
    st.buffer = string_buffer
    st.buffer_size = len(st.buffer)
    st._parent = parent
    st._check()
    return st


def gen_dict_entry(key: str, value: str, parent: None | ReadWriteKaitaiStruct = None):
    de = Vox.DictEntry()
    de.key = gen_string(key)
    de.key._parent = de
    de.value = gen_string(value)
    de.value._parent = de
    de._parent = parent
    de._check()
    return de


def gen_dict(
    info: dict[str, str] = {}, parent: None | ReadWriteKaitaiStruct = None
) -> Vox.Dict:
    d = Vox.Dict()
    d.num_pairs = len(info)
    d.entries = [gen_dict_entry(k, v, d) for k, v in info.items()]
    d._parent = parent
    d._check()
    return d


def gen_color(
    color: list[int, int, int, int], parent: None | ReadWriteKaitaiStruct = None
):
    cobj = Vox.Color()
    cobj.r, cobj.g, cobj.b, cobj.a = color
    cobj._parent = parent
    cobj._check()
    return cobj


def gen_SIZE_content(
    chunk_data: np.typing.ArrayLike, parent: None | ReadWriteKaitaiStruct = None
):
    sc = Vox.SizeChunk()
    sc.size_z, sc.size_x, sc.size_y = chunk_data.shape
    sc._parent = parent
    sc._check()
    return sc


def gen_XYZI_content(chunk_data, i=1, parent: None | ReadWriteKaitaiStruct = None):
    xyzi = Vox.XyziChunk()
    voxels = []
    for point in np.argwhere(chunk_data):
        vox = Vox.Voxel()
        vox.z, vox.x, vox.y = point
        vox.color_index = i
    xyzi.num_voxels = len(voxels)
    xyzi.voxels = voxels
    xyzi._parent = parent
    xyzi._check()
    return xyzi


def gen_nTRN_content(
    node_id,
    child_id,
    transform=None,
    rotation=None,
    parent: None | ReadWriteKaitaiStruct = None,
):
    nTRN = Vox.NtrnChunk()
    nTRN.node_id = node_id
    nTRN.node_attributes = gen_dict({}, parent=nTRN)
    nTRN.child_node_id = child_id
    nTRN.layer_id = 0xFFFFFFFF
    nTRN.reserved = b"\xff\xff\xff\xff"
    nTRN.num_frames = 1
    frame_dict = {}
    nTRN._parent = parent
    if transform is not None:
        x, y, z = transform
        frame_dict["_t"] = f"{x} {y} {z}"
    if rotation is not None:
        raise NotImplementedError("Haven't done rotation yet")
    nTRN.frames = [gen_dict(frame_dict, parent=nTRN)]
    nTRN._check()
    return nTRN


def gen_nGRP_content(node_id, child_ids, parent: None | ReadWriteKaitaiStruct = None):
    nGRP = Vox.NgrpChunk()
    nGRP.node_id = node_id
    nGRP.node_attributes = gen_dict(parent=nGRP)
    nGRP.num_child_nodes = len(child_ids)
    nGRP.child_node_ids = child_ids
    nGRP._parent = parent
    nGRP._check()
    return nGRP


def gen_model(model_id, parent: None | ReadWriteKaitaiStruct = None):
    model = Vox.Model()
    model.model_id = model_id
    model.model_attributes = gen_dict(parent=model)
    model._parent = parent
    return model


def gen_nSHP_content(node_id, model_id, parent: None | ReadWriteKaitaiStruct = None):
    nSHP = Vox.NshpChunk()
    nSHP.node_id = node_id
    nSHP.node_attributes = gen_dict(parent=nSHP)
    nSHP.num_models = 1
    nSHP.models = [gen_model(model_id, parent=nSHP)]
    nSHP._parent = parent
    return nSHP


def gen_RGBA_content(colors, parent: None | ReadWriteKaitaiStruct = None):
    colors = colors + [[0, 0, 0, 0xFF]] * (256 - len(colors))
    RGBA = Vox.RgbaChunk()
    RGBA.colors = [gen_color(color, parent=RGBA) for color in colors]
    RGBA._parent = parent
    return RGBA


def get_size(struct: ReadWriteKaitaiStruct, guess=None):
    if guess is None:
        guess = 4 * 256**3
    match type(struct):
        case Vox.Chunk:
            return 4 * 3 + struct.content_size + struct.children_size
        case Vox.SizeChunk:
            return 12
        case Vox.RgbaChunk:
            return 4 * 256
        case Vox.ChunkList:
            return sum([get_size(chunk) for chunk in struct.chunks])

        case Vox.String:
            return 4 + struct.buffer_size
        case Vox.DictEntry:
            return get_size(struct.key) + get_size(struct.value)
        case Vox.Dict:
            return 4 + sum([get_size(entry) for entry in struct.entries])
        case Vox.Model:
            return 4 + get_size(struct.model_attributes)
        case Vox.XyziChunk:
            return 4 + 4 * struct.num_voxels
        case Vox.NtrnChunk:
            # node_id,child_node_id,layer_id,num_frames
            return (
                4  # node_id
                + 4  # child_node
                + 4  # layer_id
                + 4  # num_frames
                + get_size(struct.node_attributes)
                + get_size(struct.frames)
            )
        case Vox.NgrpChunk:
            return (
                4  # node id
                + 4  # num_child_nodes
                + 4 * struct.child_node_ids
                + get_size(struct.node_attributes)
            )
        case _:
            warnings.warn("Hit the check_size funciton")
            return check_size(struct, guess=guess)


def check_size(struct: ReadWriteKaitaiStruct, guess=4 * 256**3):
    bio = io.BytesIO(bytes(guess))
    _io = KaitaiStream(bio)
    struct._write(_io)
    pos = _io._io.tell()
    bio.close()
    return pos
