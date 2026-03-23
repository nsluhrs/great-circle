from kaitaistruct import ReadWriteKaitaiStruct

from great_circle.vox.vox import Vox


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
    de.key._check()
    de.value = gen_string(value)
    de.value._parent = de
    de.value._check()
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


def gen_model(model_id, parent: None | ReadWriteKaitaiStruct = None):
    model = Vox.Model()
    model.model_id = model_id
    model.model_attributes = gen_dict(parent=model)
    model._parent = parent
    model._check()
    return model
