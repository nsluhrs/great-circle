from kaitaistruct import ReadWriteKaitaiStruct,KaitaiStream
import io
import inspect
from great_circle.vox import writer

class SizeTrackingIO(io.RawIOBase):
    def __init__(self):
        self._pos = 0
        self._size = 0

    def write(self, b):
        n = len(b)
        self._pos += n
        self._size = max(self._size, self._pos)
        return n

    def seek(self, offset, whence=io.SEEK_SET):
        if whence == io.SEEK_SET:
            self._pos = offset
        elif whence == io.SEEK_CUR:
            self._pos += offset
        elif whence == io.SEEK_END:
            self._pos = self._size + offset
        else:
            raise ValueError("invalid whence")

        return self._pos

    def tell(self):
        return self._pos

    def truncate(self, size=None):
        if size is None:
            size = self._pos
        self._size = size
        if self._pos > size:
            self._pos = size
        return size

    @property
    def size(self):
        self._size +=16
        return self._size