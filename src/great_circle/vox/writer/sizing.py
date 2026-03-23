import io
import warnings

from kaitaistruct import KaitaiStream, ReadWriteKaitaiStruct

from great_circle.vox.vox import Vox


def get_size(struct: ReadWriteKaitaiStruct, guess=None):
    if guess is None:
        guess = 4 * 256**3
    match struct:
        case Vox.Chunk():
            return 4 * 3 + struct.content_size + struct.children_size
        case Vox.SizeChunk():
            return 3 * 4
        case Vox.RgbaChunk():
            return 4 * 256
        case Vox.ChunkList():
            return sum([get_size(chunk) for chunk in struct.chunks])

        case Vox.String():
            return 4 + struct.buffer_size
        case Vox.DictEntry():
            return get_size(struct.key) + get_size(struct.value)
        case Vox.Dict():
            return 4 + sum([get_size(entry) for entry in struct.entries])
        case Vox.Model():
            return 4 + get_size(struct.model_attributes)
        case Vox.XyziChunk():
            return 4 + 4 * struct.num_voxels
        case Vox.NtrnChunk():
            # node_id,child_node_id,layer_id,num_frames
            return (
                4  # node_id
                + get_size(struct.node_attributes)
                + 4  # reserved
                + 4  # child_node_id
                + 4  # layer_id
                + 4  # num_frames
                + sum(get_size(frame) for frame in struct.frames)
            )
        case Vox.NgrpChunk():
            return (
                4  # node id
                + 4  # num_child_nodes
                + 4 * struct.num_child_nodes
                + get_size(struct.node_attributes)
            )
        case Vox.NshpChunk():
            return (
                4
                + get_size(struct.node_attributes)
                + 4
                + sum(get_size(model) for model in struct.models)
            )
        case Vox():
            return 4 + 4 + get_size(struct.main)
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
