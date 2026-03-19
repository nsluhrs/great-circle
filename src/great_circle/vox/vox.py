# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import BytesIO, KaitaiStream, ReadWriteKaitaiStruct

if getattr(kaitaistruct, "API_VERSION", (0, 9)) < (0, 11):
    raise Exception(
        "Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s"
        % (kaitaistruct.__version__)
    )


class Vox(ReadWriteKaitaiStruct):
    def __init__(self, _io=None, _parent=None, _root=None):
        super(Vox, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self

    def _read(self):
        self.magic = self._io.read_bytes(4)
        if not self.magic == b"\x56\x4f\x58\x20":
            raise kaitaistruct.ValidationNotEqualError(
                b"\x56\x4f\x58\x20", self.magic, self._io, "/seq/0"
            )
        self.version = self._io.read_u4le()
        self.main = Vox.Chunk(self._io, self, self._root)
        self.main._read()
        self._dirty = False

    def _fetch_instances(self):
        pass
        self.main._fetch_instances()

    def _write__seq(self, io=None):
        super(Vox, self)._write__seq(io)
        self._io.write_bytes(self.magic)
        self._io.write_u4le(self.version)
        self.main._write__seq(self._io)

    def _check(self):
        if len(self.magic) != 4:
            raise kaitaistruct.ConsistencyError("magic", 4, len(self.magic))
        if not self.magic == b"\x56\x4f\x58\x20":
            raise kaitaistruct.ValidationNotEqualError(
                b"\x56\x4f\x58\x20", self.magic, None, "/seq/0"
            )
        if self.main._root != self._root:
            raise kaitaistruct.ConsistencyError("main", self._root, self.main._root)
        if self.main._parent != self:
            raise kaitaistruct.ConsistencyError("main", self, self.main._parent)
        self._dirty = False

    class Chunk(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.Chunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.chunk_id = (self._io.read_bytes(4)).decode("ASCII")
            self.content_size = self._io.read_u4le()
            self.children_size = self._io.read_u4le()
            _on = self.chunk_id
            if _on == "LAYR":
                pass
                self._raw_content = self._io.read_bytes(self.content_size)
                _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                self.content = Vox.LayrChunk(_io__raw_content, self, self._root)
                self.content._read()
            elif _on == "MATL":
                pass
                self._raw_content = self._io.read_bytes(self.content_size)
                _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                self.content = Vox.MatlChunk(_io__raw_content, self, self._root)
                self.content._read()
            elif _on == "RGBA":
                pass
                self._raw_content = self._io.read_bytes(self.content_size)
                _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                self.content = Vox.RgbaChunk(_io__raw_content, self, self._root)
                self.content._read()
            elif _on == "SIZE":
                pass
                self._raw_content = self._io.read_bytes(self.content_size)
                _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                self.content = Vox.SizeChunk(_io__raw_content, self, self._root)
                self.content._read()
            elif _on == "XYZI":
                pass
                self._raw_content = self._io.read_bytes(self.content_size)
                _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                self.content = Vox.XyziChunk(_io__raw_content, self, self._root)
                self.content._read()
            elif _on == "nGRP":
                pass
                self._raw_content = self._io.read_bytes(self.content_size)
                _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                self.content = Vox.NgrpChunk(_io__raw_content, self, self._root)
                self.content._read()
            elif _on == "nSHP":
                pass
                self._raw_content = self._io.read_bytes(self.content_size)
                _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                self.content = Vox.NshpChunk(_io__raw_content, self, self._root)
                self.content._read()
            elif _on == "nTRN":
                pass
                self._raw_content = self._io.read_bytes(self.content_size)
                _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                self.content = Vox.NtrnChunk(_io__raw_content, self, self._root)
                self.content._read()
            elif _on == "rOBJ":
                pass
                self._raw_content = self._io.read_bytes(self.content_size)
                _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                self.content = Vox.RobjChunk(_io__raw_content, self, self._root)
                self.content._read()
            else:
                pass
                self.content = self._io.read_bytes(self.content_size)
            if self.children_size > 0:
                pass
                self._raw_children = self._io.read_bytes(self.children_size)
                _io__raw_children = KaitaiStream(BytesIO(self._raw_children))
                self.children = Vox.ChunkList(_io__raw_children, self, self._root)
                self.children._read()

            self._dirty = False

        def _fetch_instances(self):
            pass
            _on = self.chunk_id
            if _on == "LAYR":
                pass
                self.content._fetch_instances()
            elif _on == "MATL":
                pass
                self.content._fetch_instances()
            elif _on == "RGBA":
                pass
                self.content._fetch_instances()
            elif _on == "SIZE":
                pass
                self.content._fetch_instances()
            elif _on == "XYZI":
                pass
                self.content._fetch_instances()
            elif _on == "nGRP":
                pass
                self.content._fetch_instances()
            elif _on == "nSHP":
                pass
                self.content._fetch_instances()
            elif _on == "nTRN":
                pass
                self.content._fetch_instances()
            elif _on == "rOBJ":
                pass
                self.content._fetch_instances()
            else:
                pass
            if self.children_size > 0:
                pass
                self.children._fetch_instances()

        def _write__seq(self, io=None):
            super(Vox.Chunk, self)._write__seq(io)
            self._io.write_bytes((self.chunk_id).encode("ASCII"))
            self._io.write_u4le(self.content_size)
            self._io.write_u4le(self.children_size)
            _on = self.chunk_id
            if _on == "LAYR":
                pass
                _io__raw_content = KaitaiStream(BytesIO(bytearray(self.content_size)))
                self._io.add_child_stream(_io__raw_content)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.content_size))

                def handler(parent, _io__raw_content=_io__raw_content):
                    self._raw_content = _io__raw_content.to_byte_array()
                    if len(self._raw_content) != self.content_size:
                        raise kaitaistruct.ConsistencyError(
                            "raw(content)", self.content_size, len(self._raw_content)
                        )
                    parent.write_bytes(self._raw_content)

                _io__raw_content.write_back_handler = KaitaiStream.WriteBackHandler(
                    _pos2, handler
                )
                self.content._write__seq(_io__raw_content)
            elif _on == "MATL":
                pass
                _io__raw_content = KaitaiStream(BytesIO(bytearray(self.content_size)))
                self._io.add_child_stream(_io__raw_content)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.content_size))

                def handler(parent, _io__raw_content=_io__raw_content):
                    self._raw_content = _io__raw_content.to_byte_array()
                    if len(self._raw_content) != self.content_size:
                        raise kaitaistruct.ConsistencyError(
                            "raw(content)", self.content_size, len(self._raw_content)
                        )
                    parent.write_bytes(self._raw_content)

                _io__raw_content.write_back_handler = KaitaiStream.WriteBackHandler(
                    _pos2, handler
                )
                self.content._write__seq(_io__raw_content)
            elif _on == "RGBA":
                pass
                _io__raw_content = KaitaiStream(BytesIO(bytearray(self.content_size)))
                self._io.add_child_stream(_io__raw_content)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.content_size))

                def handler(parent, _io__raw_content=_io__raw_content):
                    self._raw_content = _io__raw_content.to_byte_array()
                    if len(self._raw_content) != self.content_size:
                        raise kaitaistruct.ConsistencyError(
                            "raw(content)", self.content_size, len(self._raw_content)
                        )
                    parent.write_bytes(self._raw_content)

                _io__raw_content.write_back_handler = KaitaiStream.WriteBackHandler(
                    _pos2, handler
                )
                self.content._write__seq(_io__raw_content)
            elif _on == "SIZE":
                pass
                _io__raw_content = KaitaiStream(BytesIO(bytearray(self.content_size)))
                self._io.add_child_stream(_io__raw_content)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.content_size))

                def handler(parent, _io__raw_content=_io__raw_content):
                    self._raw_content = _io__raw_content.to_byte_array()
                    if len(self._raw_content) != self.content_size:
                        raise kaitaistruct.ConsistencyError(
                            "raw(content)", self.content_size, len(self._raw_content)
                        )
                    parent.write_bytes(self._raw_content)

                _io__raw_content.write_back_handler = KaitaiStream.WriteBackHandler(
                    _pos2, handler
                )
                self.content._write__seq(_io__raw_content)
            elif _on == "XYZI":
                pass
                _io__raw_content = KaitaiStream(BytesIO(bytearray(self.content_size)))
                self._io.add_child_stream(_io__raw_content)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.content_size))

                def handler(parent, _io__raw_content=_io__raw_content):
                    self._raw_content = _io__raw_content.to_byte_array()
                    if len(self._raw_content) != self.content_size:
                        raise kaitaistruct.ConsistencyError(
                            "raw(content)", self.content_size, len(self._raw_content)
                        )
                    parent.write_bytes(self._raw_content)

                _io__raw_content.write_back_handler = KaitaiStream.WriteBackHandler(
                    _pos2, handler
                )
                self.content._write__seq(_io__raw_content)
            elif _on == "nGRP":
                pass
                _io__raw_content = KaitaiStream(BytesIO(bytearray(self.content_size)))
                self._io.add_child_stream(_io__raw_content)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.content_size))

                def handler(parent, _io__raw_content=_io__raw_content):
                    self._raw_content = _io__raw_content.to_byte_array()
                    if len(self._raw_content) != self.content_size:
                        raise kaitaistruct.ConsistencyError(
                            "raw(content)", self.content_size, len(self._raw_content)
                        )
                    parent.write_bytes(self._raw_content)

                _io__raw_content.write_back_handler = KaitaiStream.WriteBackHandler(
                    _pos2, handler
                )
                self.content._write__seq(_io__raw_content)
            elif _on == "nSHP":
                pass
                _io__raw_content = KaitaiStream(BytesIO(bytearray(self.content_size)))
                self._io.add_child_stream(_io__raw_content)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.content_size))

                def handler(parent, _io__raw_content=_io__raw_content):
                    self._raw_content = _io__raw_content.to_byte_array()
                    if len(self._raw_content) != self.content_size:
                        raise kaitaistruct.ConsistencyError(
                            "raw(content)", self.content_size, len(self._raw_content)
                        )
                    parent.write_bytes(self._raw_content)

                _io__raw_content.write_back_handler = KaitaiStream.WriteBackHandler(
                    _pos2, handler
                )
                self.content._write__seq(_io__raw_content)
            elif _on == "nTRN":
                pass
                _io__raw_content = KaitaiStream(BytesIO(bytearray(self.content_size)))
                self._io.add_child_stream(_io__raw_content)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.content_size))

                def handler(parent, _io__raw_content=_io__raw_content):
                    self._raw_content = _io__raw_content.to_byte_array()
                    if len(self._raw_content) != self.content_size:
                        raise kaitaistruct.ConsistencyError(
                            "raw(content)", self.content_size, len(self._raw_content)
                        )
                    parent.write_bytes(self._raw_content)

                _io__raw_content.write_back_handler = KaitaiStream.WriteBackHandler(
                    _pos2, handler
                )
                self.content._write__seq(_io__raw_content)
            elif _on == "rOBJ":
                pass
                _io__raw_content = KaitaiStream(BytesIO(bytearray(self.content_size)))
                self._io.add_child_stream(_io__raw_content)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.content_size))

                def handler(parent, _io__raw_content=_io__raw_content):
                    self._raw_content = _io__raw_content.to_byte_array()
                    if len(self._raw_content) != self.content_size:
                        raise kaitaistruct.ConsistencyError(
                            "raw(content)", self.content_size, len(self._raw_content)
                        )
                    parent.write_bytes(self._raw_content)

                _io__raw_content.write_back_handler = KaitaiStream.WriteBackHandler(
                    _pos2, handler
                )
                self.content._write__seq(_io__raw_content)
            else:
                pass
                self._io.write_bytes(self.content)
            if self.children_size > 0:
                pass
                _io__raw_children = KaitaiStream(BytesIO(bytearray(self.children_size)))
                self._io.add_child_stream(_io__raw_children)
                _pos2 = self._io.pos()
                self._io.seek(self._io.pos() + (self.children_size))

                def handler(parent, _io__raw_children=_io__raw_children):
                    self._raw_children = _io__raw_children.to_byte_array()
                    if len(self._raw_children) != self.children_size:
                        raise kaitaistruct.ConsistencyError(
                            "raw(children)", self.children_size, len(self._raw_children)
                        )
                    parent.write_bytes(self._raw_children)

                _io__raw_children.write_back_handler = KaitaiStream.WriteBackHandler(
                    _pos2, handler
                )
                self.children._write__seq(_io__raw_children)

        def _check(self):
            if len((self.chunk_id).encode("ASCII")) != 4:
                raise kaitaistruct.ConsistencyError(
                    "chunk_id", 4, len((self.chunk_id).encode("ASCII"))
                )
            _on = self.chunk_id
            if _on == "LAYR":
                pass
                if self.content._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "content", self._root, self.content._root
                    )
                if self.content._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "content", self, self.content._parent
                    )
            elif _on == "MATL":
                pass
                if self.content._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "content", self._root, self.content._root
                    )
                if self.content._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "content", self, self.content._parent
                    )
            elif _on == "RGBA":
                pass
                if self.content._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "content", self._root, self.content._root
                    )
                if self.content._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "content", self, self.content._parent
                    )
            elif _on == "SIZE":
                pass
                if self.content._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "content", self._root, self.content._root
                    )
                if self.content._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "content", self, self.content._parent
                    )
            elif _on == "XYZI":
                pass
                if self.content._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "content", self._root, self.content._root
                    )
                if self.content._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "content", self, self.content._parent
                    )
            elif _on == "nGRP":
                pass
                if self.content._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "content", self._root, self.content._root
                    )
                if self.content._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "content", self, self.content._parent
                    )
            elif _on == "nSHP":
                pass
                if self.content._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "content", self._root, self.content._root
                    )
                if self.content._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "content", self, self.content._parent
                    )
            elif _on == "nTRN":
                pass
                if self.content._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "content", self._root, self.content._root
                    )
                if self.content._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "content", self, self.content._parent
                    )
            elif _on == "rOBJ":
                pass
                if self.content._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "content", self._root, self.content._root
                    )
                if self.content._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "content", self, self.content._parent
                    )
            else:
                pass
                if len(self.content) != self.content_size:
                    raise kaitaistruct.ConsistencyError(
                        "content", self.content_size, len(self.content)
                    )
            if self.children_size > 0:
                pass
                if self.children._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "children", self._root, self.children._root
                    )
                if self.children._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "children", self, self.children._parent
                    )

            self._dirty = False

    class ChunkList(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.ChunkList, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.chunks = []
            i = 0
            while not self._io.is_eof():
                _t_chunks = Vox.Chunk(self._io, self, self._root)
                try:
                    _t_chunks._read()
                finally:
                    self.chunks.append(_t_chunks)
                i += 1

            self._dirty = False

        def _fetch_instances(self):
            pass
            for i in range(len(self.chunks)):
                pass
                self.chunks[i]._fetch_instances()

        def _write__seq(self, io=None):
            super(Vox.ChunkList, self)._write__seq(io)
            for i in range(len(self.chunks)):
                pass
                if self._io.is_eof():
                    raise kaitaistruct.ConsistencyError(
                        "chunks", 0, self._io.size() - self._io.pos()
                    )
                self.chunks[i]._write__seq(self._io)

            if not self._io.is_eof():
                raise kaitaistruct.ConsistencyError(
                    "chunks", 0, self._io.size() - self._io.pos()
                )

        def _check(self):
            for i in range(len(self.chunks)):
                pass
                if self.chunks[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "chunks", self._root, self.chunks[i]._root
                    )
                if self.chunks[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "chunks", self, self.chunks[i]._parent
                    )

            self._dirty = False

    class Color(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.Color, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.r = self._io.read_u1()
            self.g = self._io.read_u1()
            self.b = self._io.read_u1()
            self.a = self._io.read_u1()
            self._dirty = False

        def _fetch_instances(self):
            pass

        def _write__seq(self, io=None):
            super(Vox.Color, self)._write__seq(io)
            self._io.write_u1(self.r)
            self._io.write_u1(self.g)
            self._io.write_u1(self.b)
            self._io.write_u1(self.a)

        def _check(self):
            self._dirty = False

    class Dict(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.Dict, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.num_pairs = self._io.read_u4le()
            self.entries = []
            for i in range(self.num_pairs):
                _t_entries = Vox.DictEntry(self._io, self, self._root)
                try:
                    _t_entries._read()
                finally:
                    self.entries.append(_t_entries)

            self._dirty = False

        def _fetch_instances(self):
            pass
            for i in range(len(self.entries)):
                pass
                self.entries[i]._fetch_instances()

        def _write__seq(self, io=None):
            super(Vox.Dict, self)._write__seq(io)
            self._io.write_u4le(self.num_pairs)
            for i in range(len(self.entries)):
                pass
                self.entries[i]._write__seq(self._io)

        def _check(self):
            if len(self.entries) != self.num_pairs:
                raise kaitaistruct.ConsistencyError(
                    "entries", self.num_pairs, len(self.entries)
                )
            for i in range(len(self.entries)):
                pass
                if self.entries[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "entries", self._root, self.entries[i]._root
                    )
                if self.entries[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "entries", self, self.entries[i]._parent
                    )

            self._dirty = False

    class DictEntry(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.DictEntry, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.key = Vox.String(self._io, self, self._root)
            self.key._read()
            self.value = Vox.String(self._io, self, self._root)
            self.value._read()
            self._dirty = False

        def _fetch_instances(self):
            pass
            self.key._fetch_instances()
            self.value._fetch_instances()

        def _write__seq(self, io=None):
            super(Vox.DictEntry, self)._write__seq(io)
            self.key._write__seq(self._io)
            self.value._write__seq(self._io)

        def _check(self):
            if self.key._root != self._root:
                raise kaitaistruct.ConsistencyError("key", self._root, self.key._root)
            if self.key._parent != self:
                raise kaitaistruct.ConsistencyError("key", self, self.key._parent)
            if self.value._root != self._root:
                raise kaitaistruct.ConsistencyError(
                    "value", self._root, self.value._root
                )
            if self.value._parent != self:
                raise kaitaistruct.ConsistencyError("value", self, self.value._parent)
            self._dirty = False

    class ImapChunk(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.ImapChunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.palette_idx_association = []
            for i in range(256):
                self.palette_idx_association.append(self._io.read_u4le())

            self._dirty = False

        def _fetch_instances(self):
            pass
            for i in range(len(self.palette_idx_association)):
                pass

        def _write__seq(self, io=None):
            super(Vox.ImapChunk, self)._write__seq(io)
            for i in range(len(self.palette_idx_association)):
                pass
                self._io.write_u4le(self.palette_idx_association[i])

        def _check(self):
            if len(self.palette_idx_association) != 256:
                raise kaitaistruct.ConsistencyError(
                    "palette_idx_association", 256, len(self.palette_idx_association)
                )
            for i in range(len(self.palette_idx_association)):
                pass

            self._dirty = False

    class LayrChunk(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.LayrChunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.layer_id = self._io.read_u4le()
            self.layer_attribute = Vox.Dict(self._io, self, self._root)
            self.layer_attribute._read()
            self.reserved = self._io.read_bytes(4)
            if not self.reserved == b"\xff\xff\xff\xff":
                raise kaitaistruct.ValidationNotEqualError(
                    b"\xff\xff\xff\xff",
                    self.reserved,
                    self._io,
                    "/types/layr_chunk/seq/2",
                )
            self._dirty = False

        def _fetch_instances(self):
            pass
            self.layer_attribute._fetch_instances()

        def _write__seq(self, io=None):
            super(Vox.LayrChunk, self)._write__seq(io)
            self._io.write_u4le(self.layer_id)
            self.layer_attribute._write__seq(self._io)
            self._io.write_bytes(self.reserved)

        def _check(self):
            if self.layer_attribute._root != self._root:
                raise kaitaistruct.ConsistencyError(
                    "layer_attribute", self._root, self.layer_attribute._root
                )
            if self.layer_attribute._parent != self:
                raise kaitaistruct.ConsistencyError(
                    "layer_attribute", self, self.layer_attribute._parent
                )
            if len(self.reserved) != 4:
                raise kaitaistruct.ConsistencyError("reserved", 4, len(self.reserved))
            if not self.reserved == b"\xff\xff\xff\xff":
                raise kaitaistruct.ValidationNotEqualError(
                    b"\xff\xff\xff\xff", self.reserved, None, "/types/layr_chunk/seq/2"
                )
            self._dirty = False

    class MatlChunk(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.MatlChunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.material_id = self._io.read_u4le()
            self.material_properties = Vox.Dict(self._io, self, self._root)
            self.material_properties._read()
            self._dirty = False

        def _fetch_instances(self):
            pass
            self.material_properties._fetch_instances()

        def _write__seq(self, io=None):
            super(Vox.MatlChunk, self)._write__seq(io)
            self._io.write_u4le(self.material_id)
            self.material_properties._write__seq(self._io)

        def _check(self):
            if self.material_properties._root != self._root:
                raise kaitaistruct.ConsistencyError(
                    "material_properties", self._root, self.material_properties._root
                )
            if self.material_properties._parent != self:
                raise kaitaistruct.ConsistencyError(
                    "material_properties", self, self.material_properties._parent
                )
            self._dirty = False

    class Model(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.Model, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.model_id = self._io.read_u4le()
            self.model_attributes = Vox.Dict(self._io, self, self._root)
            self.model_attributes._read()
            self._dirty = False

        def _fetch_instances(self):
            pass
            self.model_attributes._fetch_instances()

        def _write__seq(self, io=None):
            super(Vox.Model, self)._write__seq(io)
            self._io.write_u4le(self.model_id)
            self.model_attributes._write__seq(self._io)

        def _check(self):
            if self.model_attributes._root != self._root:
                raise kaitaistruct.ConsistencyError(
                    "model_attributes", self._root, self.model_attributes._root
                )
            if self.model_attributes._parent != self:
                raise kaitaistruct.ConsistencyError(
                    "model_attributes", self, self.model_attributes._parent
                )
            self._dirty = False

    class NgrpChunk(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.NgrpChunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.node_id = self._io.read_u4le()
            self.node_attributes = Vox.Dict(self._io, self, self._root)
            self.node_attributes._read()
            self.num_child_nodes = self._io.read_u4le()
            self.child_node_ids = []
            for i in range(self.num_child_nodes):
                self.child_node_ids.append(self._io.read_u4le())

            self._dirty = False

        def _fetch_instances(self):
            pass
            self.node_attributes._fetch_instances()
            for i in range(len(self.child_node_ids)):
                pass

        def _write__seq(self, io=None):
            super(Vox.NgrpChunk, self)._write__seq(io)
            self._io.write_u4le(self.node_id)
            self.node_attributes._write__seq(self._io)
            self._io.write_u4le(self.num_child_nodes)
            for i in range(len(self.child_node_ids)):
                pass
                self._io.write_u4le(self.child_node_ids[i])

        def _check(self):
            if self.node_attributes._root != self._root:
                raise kaitaistruct.ConsistencyError(
                    "node_attributes", self._root, self.node_attributes._root
                )
            if self.node_attributes._parent != self:
                raise kaitaistruct.ConsistencyError(
                    "node_attributes", self, self.node_attributes._parent
                )
            if len(self.child_node_ids) != self.num_child_nodes:
                raise kaitaistruct.ConsistencyError(
                    "child_node_ids", self.num_child_nodes, len(self.child_node_ids)
                )
            for i in range(len(self.child_node_ids)):
                pass

            self._dirty = False

    class NshpChunk(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.NshpChunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.node_id = self._io.read_u4le()
            self.node_attributes = Vox.Dict(self._io, self, self._root)
            self.node_attributes._read()
            self.num_models = self._io.read_u4le()
            self.models = []
            for i in range(self.num_models):
                _t_models = Vox.Model(self._io, self, self._root)
                try:
                    _t_models._read()
                finally:
                    self.models.append(_t_models)

            self._dirty = False

        def _fetch_instances(self):
            pass
            self.node_attributes._fetch_instances()
            for i in range(len(self.models)):
                pass
                self.models[i]._fetch_instances()

        def _write__seq(self, io=None):
            super(Vox.NshpChunk, self)._write__seq(io)
            self._io.write_u4le(self.node_id)
            self.node_attributes._write__seq(self._io)
            self._io.write_u4le(self.num_models)
            for i in range(len(self.models)):
                pass
                self.models[i]._write__seq(self._io)

        def _check(self):
            if self.node_attributes._root != self._root:
                raise kaitaistruct.ConsistencyError(
                    "node_attributes", self._root, self.node_attributes._root
                )
            if self.node_attributes._parent != self:
                raise kaitaistruct.ConsistencyError(
                    "node_attributes", self, self.node_attributes._parent
                )
            if len(self.models) != self.num_models:
                raise kaitaistruct.ConsistencyError(
                    "models", self.num_models, len(self.models)
                )
            for i in range(len(self.models)):
                pass
                if self.models[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "models", self._root, self.models[i]._root
                    )
                if self.models[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "models", self, self.models[i]._parent
                    )

            self._dirty = False

    class NtrnChunk(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.NtrnChunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.node_id = self._io.read_u4le()
            self.node_attributes = Vox.Dict(self._io, self, self._root)
            self.node_attributes._read()
            self.child_node_id = self._io.read_u4le()
            self.reserved = self._io.read_bytes(4)
            if not self.reserved == b"\xff\xff\xff\xff":
                raise kaitaistruct.ValidationNotEqualError(
                    b"\xff\xff\xff\xff",
                    self.reserved,
                    self._io,
                    "/types/ntrn_chunk/seq/3",
                )
            self.layer_id = self._io.read_u4le()
            self.num_frames = self._io.read_u4le()
            self.frames = []
            for i in range(self.num_frames):
                _t_frames = Vox.Dict(self._io, self, self._root)
                try:
                    _t_frames._read()
                finally:
                    self.frames.append(_t_frames)

            self._dirty = False

        def _fetch_instances(self):
            pass
            self.node_attributes._fetch_instances()
            for i in range(len(self.frames)):
                pass
                self.frames[i]._fetch_instances()

        def _write__seq(self, io=None):
            super(Vox.NtrnChunk, self)._write__seq(io)
            self._io.write_u4le(self.node_id)
            self.node_attributes._write__seq(self._io)
            self._io.write_u4le(self.child_node_id)
            self._io.write_bytes(self.reserved)
            self._io.write_u4le(self.layer_id)
            self._io.write_u4le(self.num_frames)
            for i in range(len(self.frames)):
                pass
                self.frames[i]._write__seq(self._io)

        def _check(self):
            if self.node_attributes._root != self._root:
                raise kaitaistruct.ConsistencyError(
                    "node_attributes", self._root, self.node_attributes._root
                )
            if self.node_attributes._parent != self:
                raise kaitaistruct.ConsistencyError(
                    "node_attributes", self, self.node_attributes._parent
                )
            if len(self.reserved) != 4:
                raise kaitaistruct.ConsistencyError("reserved", 4, len(self.reserved))
            if not self.reserved == b"\xff\xff\xff\xff":
                raise kaitaistruct.ValidationNotEqualError(
                    b"\xff\xff\xff\xff", self.reserved, None, "/types/ntrn_chunk/seq/3"
                )
            if len(self.frames) != self.num_frames:
                raise kaitaistruct.ConsistencyError(
                    "frames", self.num_frames, len(self.frames)
                )
            for i in range(len(self.frames)):
                pass
                if self.frames[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "frames", self._root, self.frames[i]._root
                    )
                if self.frames[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "frames", self, self.frames[i]._parent
                    )

            self._dirty = False

    class RgbaChunk(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.RgbaChunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.colors = []
            for i in range(256):
                _t_colors = Vox.Color(self._io, self, self._root)
                try:
                    _t_colors._read()
                finally:
                    self.colors.append(_t_colors)

            self._dirty = False

        def _fetch_instances(self):
            pass
            for i in range(len(self.colors)):
                pass
                self.colors[i]._fetch_instances()

        def _write__seq(self, io=None):
            super(Vox.RgbaChunk, self)._write__seq(io)
            for i in range(len(self.colors)):
                pass
                self.colors[i]._write__seq(self._io)

        def _check(self):
            if len(self.colors) != 256:
                raise kaitaistruct.ConsistencyError("colors", 256, len(self.colors))
            for i in range(len(self.colors)):
                pass
                if self.colors[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "colors", self._root, self.colors[i]._root
                    )
                if self.colors[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "colors", self, self.colors[i]._parent
                    )

            self._dirty = False

    class RobjChunk(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.RobjChunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.rendering_attributes = Vox.Dict(self._io, self, self._root)
            self.rendering_attributes._read()
            self._dirty = False

        def _fetch_instances(self):
            pass
            self.rendering_attributes._fetch_instances()

        def _write__seq(self, io=None):
            super(Vox.RobjChunk, self)._write__seq(io)
            self.rendering_attributes._write__seq(self._io)

        def _check(self):
            if self.rendering_attributes._root != self._root:
                raise kaitaistruct.ConsistencyError(
                    "rendering_attributes", self._root, self.rendering_attributes._root
                )
            if self.rendering_attributes._parent != self:
                raise kaitaistruct.ConsistencyError(
                    "rendering_attributes", self, self.rendering_attributes._parent
                )
            self._dirty = False

    class SizeChunk(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.SizeChunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.size_x = self._io.read_u4le()
            self.size_y = self._io.read_u4le()
            self.size_z = self._io.read_u4le()
            self._dirty = False

        def _fetch_instances(self):
            pass

        def _write__seq(self, io=None):
            super(Vox.SizeChunk, self)._write__seq(io)
            self._io.write_u4le(self.size_x)
            self._io.write_u4le(self.size_y)
            self._io.write_u4le(self.size_z)

        def _check(self):
            self._dirty = False

    class String(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.String, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.buffer_size = self._io.read_u4le()
            self.buffer = (self._io.read_bytes(self.buffer_size)).decode("ASCII")
            self._dirty = False

        def _fetch_instances(self):
            pass

        def _write__seq(self, io=None):
            super(Vox.String, self)._write__seq(io)
            self._io.write_u4le(self.buffer_size)
            self._io.write_bytes((self.buffer).encode("ASCII"))

        def _check(self):
            if len((self.buffer).encode("ASCII")) != self.buffer_size:
                raise kaitaistruct.ConsistencyError(
                    "buffer", self.buffer_size, len((self.buffer).encode("ASCII"))
                )
            self._dirty = False

    class Voxel(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.Voxel, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.x = self._io.read_u1()
            self.y = self._io.read_u1()
            self.z = self._io.read_u1()
            self.color_index = self._io.read_u1()
            self._dirty = False

        def _fetch_instances(self):
            pass

        def _write__seq(self, io=None):
            super(Vox.Voxel, self)._write__seq(io)
            self._io.write_u1(self.x)
            self._io.write_u1(self.y)
            self._io.write_u1(self.z)
            self._io.write_u1(self.color_index)

        def _check(self):
            self._dirty = False

    class XyziChunk(ReadWriteKaitaiStruct):
        def __init__(self, _io=None, _parent=None, _root=None):
            super(Vox.XyziChunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root

        def _read(self):
            self.num_voxels = self._io.read_u4le()
            self.voxels = []
            for i in range(self.num_voxels):
                _t_voxels = Vox.Voxel(self._io, self, self._root)
                try:
                    _t_voxels._read()
                finally:
                    self.voxels.append(_t_voxels)

            self._dirty = False

        def _fetch_instances(self):
            pass
            for i in range(len(self.voxels)):
                pass
                self.voxels[i]._fetch_instances()

        def _write__seq(self, io=None):
            super(Vox.XyziChunk, self)._write__seq(io)
            self._io.write_u4le(self.num_voxels)
            for i in range(len(self.voxels)):
                pass
                self.voxels[i]._write__seq(self._io)

        def _check(self):
            if len(self.voxels) != self.num_voxels:
                raise kaitaistruct.ConsistencyError(
                    "voxels", self.num_voxels, len(self.voxels)
                )
            for i in range(len(self.voxels)):
                pass
                if self.voxels[i]._root != self._root:
                    raise kaitaistruct.ConsistencyError(
                        "voxels", self._root, self.voxels[i]._root
                    )
                if self.voxels[i]._parent != self:
                    raise kaitaistruct.ConsistencyError(
                        "voxels", self, self.voxels[i]._parent
                    )

            self._dirty = False
