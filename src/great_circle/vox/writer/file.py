from kaitaistruct import ReadWriteKaitaiStruct

from great_circle.vox.vox import Vox


def _set_root(object, root_obj):
    for key, value in object.__dict__.items():
        if key in ["_parent", "_root"]:
            continue
        if isinstance(value, ReadWriteKaitaiStruct):
            _set_root(value, root_obj)
        elif isinstance(value, list):
            for item in value:
                if isinstance(item, ReadWriteKaitaiStruct):
                    _set_root(item, root_obj)
        else:
            continue
    object._root = root_obj
    object._check()


def gen_vox(main_chunk: Vox.Chunk) -> Vox:
    v = Vox()
    v.main = main_chunk
    v.magic = b"VOX "
    v.version = 200
    main_chunk._parent = v
    main_chunk._root = v
    _set_root(main_chunk, v)
    main_chunk._check()
    v._check()
    return v
