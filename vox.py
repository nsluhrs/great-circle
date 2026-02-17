# This is a generated file! Please edit source .ksy file and use kaitai-struct-compiler to rebuild
# type: ignore

import kaitaistruct
from kaitaistruct import KaitaiStruct, KaitaiStream, BytesIO


if getattr(kaitaistruct, 'API_VERSION', (0, 9)) < (0, 11):
    raise Exception("Incompatible Kaitai Struct Python API: 0.11 or later is required, but you have %s" % (kaitaistruct.__version__))

class Vox(KaitaiStruct):
    def __init__(self, _io, _parent=None, _root=None):
        super(Vox, self).__init__(_io)
        self._parent = _parent
        self._root = _root or self
        self._read()

    def _read(self):
        self.magic = self._io.read_bytes(4)
        if not self.magic == b"\x56\x4F\x58\x20":
            raise kaitaistruct.ValidationNotEqualError(b"\x56\x4F\x58\x20", self.magic, self._io, u"/seq/0")
        self.version = self._io.read_u4le()
        self.main = Vox.Chunk(self._io, self, self._root)


    def _fetch_instances(self):
        pass
        self.main._fetch_instances()

    class Chunk(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(Vox.Chunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.chunk_id = (self._io.read_bytes(4)).decode(u"ASCII")
            self.content_size = self._io.read_u4le()
            self.children_size = self._io.read_u4le()
            _on = self.chunk_id
            if _on == u"RGBA":
                pass
                self._raw_content = self._io.read_bytes(self.content_size)
                _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                self.content = Vox.RgbaChunk(_io__raw_content, self, self._root)
            elif _on == u"SIZE":
                pass
                self._raw_content = self._io.read_bytes(self.content_size)
                _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                self.content = Vox.SizeChunk(_io__raw_content, self, self._root)
            elif _on == u"XYZI":
                pass
                self._raw_content = self._io.read_bytes(self.content_size)
                _io__raw_content = KaitaiStream(BytesIO(self._raw_content))
                self.content = Vox.XyziChunk(_io__raw_content, self, self._root)
            else:
                pass
                self.content = self._io.read_bytes(self.content_size)
            if self.children_size > 0:
                pass
                self._raw_children = []
                self.children = []
                i = 0
                while not self._io.is_eof():
                    self._raw_children.append(self._io.read_bytes(self.children_size))
                    _io__raw_children = KaitaiStream(BytesIO(self._raw_children[-1]))
                    self.children.append(Vox.ChunkList(_io__raw_children, self, self._root))
                    i += 1




        def _fetch_instances(self):
            pass
            _on = self.chunk_id
            if _on == u"RGBA":
                pass
                self.content._fetch_instances()
            elif _on == u"SIZE":
                pass
                self.content._fetch_instances()
            elif _on == u"XYZI":
                pass
                self.content._fetch_instances()
            else:
                pass
            if self.children_size > 0:
                pass
                for i in range(len(self.children)):
                    pass
                    self.children[i]._fetch_instances()




    class ChunkList(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(Vox.ChunkList, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.chunks = []
            i = 0
            while not self._io.is_eof():
                self.chunks.append(Vox.Chunk(self._io, self, self._root))
                i += 1



        def _fetch_instances(self):
            pass
            for i in range(len(self.chunks)):
                pass
                self.chunks[i]._fetch_instances()



    class Color(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(Vox.Color, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.r = self._io.read_u1()
            self.g = self._io.read_u1()
            self.b = self._io.read_u1()
            self.a = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class RgbaChunk(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(Vox.RgbaChunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.colors = []
            for i in range(256):
                self.colors.append(Vox.Color(self._io, self, self._root))



        def _fetch_instances(self):
            pass
            for i in range(len(self.colors)):
                pass
                self.colors[i]._fetch_instances()



    class SizeChunk(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(Vox.SizeChunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.size_x = self._io.read_u4le()
            self.size_y = self._io.read_u4le()
            self.size_z = self._io.read_u4le()


        def _fetch_instances(self):
            pass


    class Voxel(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(Vox.Voxel, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.x = self._io.read_u1()
            self.y = self._io.read_u1()
            self.z = self._io.read_u1()
            self.color_index = self._io.read_u1()


        def _fetch_instances(self):
            pass


    class XyziChunk(KaitaiStruct):
        def __init__(self, _io, _parent=None, _root=None):
            super(Vox.XyziChunk, self).__init__(_io)
            self._parent = _parent
            self._root = _root
            self._read()

        def _read(self):
            self.num_voxels = self._io.read_u4le()
            self.voxels = []
            for i in range(self.num_voxels):
                self.voxels.append(Vox.Voxel(self._io, self, self._root))



        def _fetch_instances(self):
            pass
            for i in range(len(self.voxels)):
                pass
                self.voxels[i]._fetch_instances()




