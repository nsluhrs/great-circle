import pytest
from json import loads
from pathlib import Path
import numpy as np


@pytest.fixture(scope='module')
def full_chunks():
    data = loads(Path("tests/chunk_data_sample.json").read_text())
    return [np.array(c) for c in data]


@pytest.fixture(scope='module')
def offset_vals():
    return loads(Path("tests/offset_data_sample.json").read_text())


@pytest.fixture(scope='module')
def chunk_data(full_chunks):
    return full_chunks[0]


@pytest.fixture(scope='module')
def full_array():
    return np.load("tests/raw_shelled.npy", allow_pickle=True)
