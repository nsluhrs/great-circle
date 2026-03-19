from functools import cache
from itertools import product

import matplotlib.pyplot as plt
import numpy as np


def dist(x, y):
    return np.sqrt(np.square(x) + np.square(y))


def fill(x, y, radius):
    return dist(x, y) <= radius


"""
def voxel_circle(diameter=16): 
    r=diameter/2 centers=np.arange(diameter)-r+0.5 
    xv,yv=np.meshgrid(centers,centers, indexing='xy') 
    data=np.zeros([diameter,diameter],dtype=np.int8) 
    index = np.arange(diameter) 
    for ix,iy in product(index,index): 
        x=centers[ix] 
        y=centers[iy] 
        data[ix,iy]=int(fill(x,y,r)) 
    return data
"""


@cache
def voxel_circle(diameter=16):

    r = diameter / 2
    centers = np.arange(diameter) - r + 0.5
    xv, yv = np.meshgrid(centers, centers, indexing="xy")

    # Vectorized circle mask
    data = ((xv**2 + yv**2) <= r**2).astype(np.int8)

    return data


def plot_data(data):

    r = data.shape[0] / 2
    fig = plt.figure()
    ax = fig.add_subplot(1, 1, 1)
    major_ticks = np.arange(-data.shape[0] // 2, data.shape[0] // 2, 16)
    minor_ticks = np.arange(-data.shape[0] // 2, data.shape[0] // 2, 1)
    print(major_ticks)
    ax.set_xticks(major_ticks)
    ax.set_xticks(minor_ticks, minor=True)
    ax.set_yticks(major_ticks)
    ax.set_yticks(minor_ticks, minor=True)
    plt.imshow(data, extent=[-r, r, -r, r], interpolation="none")
    plt.grid(which="major")
    # plt.grid('both')
    plt.show()


def simple_data_plot(data, show=False, ax=None):
    r = data.shape[0] / 2
    if ax is None:
        ax = plt.gca()
    major_ticks = np.arange(-data.shape[0] // 2, data.shape[0] // 2, 16)
    minor_ticks = np.arange(-data.shape[0] // 2, data.shape[0] // 2, 1)
    plt.imshow(data, extent=[-r, r, -r, r], interpolation="none")
    ax.set_xticks(major_ticks)
    ax.set_xticks(minor_ticks, minor=True)
    ax.set_yticks(major_ticks)
    ax.set_yticks(minor_ticks, minor=True)
    plt.grid(which="major")
    # plt.grid('both')
    if show:
        plt.show()


def block_pad(data, block_center=False):
    start_shape = data.shape
    xshape = start_shape[0]
    new_shape = cround(xshape, block_center)
    pad_size = (new_shape - xshape) // 2
    data = np.pad(data, (pad_size, pad_size))
    return data


def crop_circle(data):
    coords = np.argwhere(data)
    x_min, y_min = coords.min(axis=0)
    x_max, y_max = coords.max(axis=0)
    return data[x_min : x_max + 1, y_min : y_max + 1]


def block_chunks(data, block_center=False):
    data = block_pad(data, block_center)
    shape = data.shape[0]
    blocks = []
    for bix, biy in product(range(0, shape, 16), range(0, shape, 16)):
        blocks.append(data[bix * 16 : (bix + 1) * 16, biy * 16 : (biy + 1) * 16])
    return blocks


def get_unique_blocks(blocks):
    pass


def blocks_to_voxel(block_data):
    return np.repeat(np.repeat(block_data, 16, axis=0), 16, axis=1)


def coarse_circle(diameter=5, voxel_size=None):
    if voxel_size is None:
        voxel_size = 16
    elif voxel_size % 2:
        raise ValueError("voxel size must be even or None")
    base = voxel_circle(voxel_size * diameter)
    return base


def adjustable_circle(diameter=5, effective_voxel_size=4, voxel_size=None):
    if voxel_size is None:
        voxel_size = 16
    elif voxel_size % 2:
        raise ValueError("voxel size must be even or None")
    if voxel_size // effective_voxel_size != voxel_size / effective_voxel_size:
        raise ValueError("voxel_size/effective_voxel_size must be an interger ratio")
    repeat = voxel_size // effective_voxel_size
    circle = np.repeat(
        np.repeat(
            voxel_circle(diameter * effective_voxel_size),
            repeat,
            axis=0,
        ),
        repeat,
        axis=1,
    )
    return circle


def cround(v, block_center=False):
    if block_center:
        return cround(v + 16) - 16
    else:
        not_aligned = bool(v & 31)
        v = (v // 32 + not_aligned) * 32
        return v


def pad_to(data, shape):
    xd, yd = data.shape
    xs, ys = shape
    return np.pad(data, ((xs - xd) // 2, (ys - yd) // 2))
