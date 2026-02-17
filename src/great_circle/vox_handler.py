from great_circle.vox import Vox
from kaitaistruct import KaitaiStream
import numpy as np
def read_vox_file(file):
    with open(file,'rb') as fp:
        vox_parsed = Vox(KaitaiStream(fp))
    return vox_parsed
def get_chunk_types(vox_parsed):
    ids=[chunk.chunk_id for chunk in vox_parsed.main.children.chunks]
    np.unique_counts()

def _read_SIZE_XYZI_pairs(vox_parsed):
    pairs=[]
    
    parts=[chunk for chunk in vox_parsed.main.children.chunks if chunk.chunk_id in ['SIZE','XYZI']]
    assert len(parts)%2 == 0
    pairs=list(zip(parts[::2],parts[1::2]))
    return pairs
    

