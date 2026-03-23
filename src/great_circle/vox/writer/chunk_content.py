from collections.abc import Iterable

from kaitaistruct import ReadWriteKaitaiStruct

from great_circle.vox.vox import Vox

from .comps import gen_color, gen_dict, gen_model


def gen_SIZE_content(size: Iterable[int], parent: None | ReadWriteKaitaiStruct = None):
    """
    Generate a SizeChunk object for Vox files.

    This function creates a SizeChunk which defines the dimensions of a 3D model
    in the voxel grid. The size parameter should contain exactly three integers
    representing width (x), height (y), and depth (z) respectively.

    Args:
        size: An iterable of three integers [width, height, depth]
        parent: Optional parent structure for the chunk

    Returns:
        Vox.SizeChunk: A configured SizeChunk object
    """

    sc = Vox.SizeChunk()

    sc.size_x, sc.size_y, sc.size_z = size
    sc._parent = parent
    sc._check()
    return sc


def gen_XYZI_content(chunk_data, parent: None | ReadWriteKaitaiStruct = None):
    """
    Generate an XYZI chunk for Vox files.

    This function creates a voxel chunk that defines the actual 3D model data.
    Each point in chunk_data should contain [z, x, y, color_index] representing
    the voxel's position and color index in the palette.

    Args:
        chunk_data: An iterable of voxel points, each with [z, x, y, color_index]
        parent: Optional parent structure for the chunk

    Returns:
        Vox.XyziChunk: A configured XYZI chunk with voxel data
    """
    xyzi = Vox.XyziChunk()
    voxels = []
    for point in chunk_data:
        vox = Vox.Voxel()
        vox.z, vox.x, vox.y, vox.color_index = point
        voxels.append(vox)
        vox._parent = xyzi
        vox._check()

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
    """
    Generate a Node Transform (nTRN) chunk for Vox files.

    This function creates a transformation chunk that defines the position
    and optionally the rotation of a node in the scene hierarchy. Currently,
    only translation (transform) is supported; rotation is not implemented.

    Args:
        node_id: The ID of the node being transformed
        child_id: The ID of the child node that this transform applies to
        transform: Optional 3-tuple (x, y, z) representing translation
        rotation: Optional rotation data (not yet implemented)
        parent: Optional parent structure for the chunk

    Returns:
        Vox.NtrnChunk: A configured nTRN chunk with transformation data

    Raises:
        NotImplementedError: When rotation data is provided
    """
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
    """
    Generate a Node Group (nGRP) chunk for Vox files.

    This function creates a group chunk that defines a hierarchical node
    in the scene graph. It associates a node with its child nodes, forming
    the structure of the voxel scene hierarchy.

    Args:
        node_id: The ID of the group node
        child_ids: List of IDs of child nodes contained in this group
        parent: Optional parent structure for the chunk

    Returns:
        Vox.NgrpChunk: A configured nGRP chunk with group data
    """
    nGRP = Vox.NgrpChunk()
    nGRP.node_id = node_id
    nGRP.node_attributes = gen_dict(parent=nGRP)
    nGRP.num_child_nodes = len(child_ids)
    nGRP.child_node_ids = child_ids
    nGRP._parent = parent
    nGRP._check()
    return nGRP


def gen_nSHP_content(node_id, model_id, parent: None | ReadWriteKaitaiStruct = None):
    """
    Generate a Node Shape (nSHP) chunk for Vox files.

    This function creates a shape chunk that associates a node with a model
    in the voxel scene. It links a node to its corresponding 3D model data.

    Args:
        node_id: The ID of the node that has this shape
        model_id: The ID of the model that this node represents
        parent: Optional parent structure for the chunk

    Returns:
        Vox.NshpChunk: A configured nSHP chunk with shape data
    """
    nSHP = Vox.NshpChunk()
    nSHP.node_id = node_id
    nSHP.node_attributes = gen_dict(parent=nSHP)
    nSHP.num_models = 1
    nSHP.models = [gen_model(model_id, parent=nSHP)]
    nSHP._parent = parent
    nSHP._check()
    return nSHP


def gen_RGBA_content(colors, parent: None | ReadWriteKaitaiStruct = None):
    """
    Generate an RGBA color palette chunk for Vox files.

    This function creates a color palette chunk that defines the color
    mapping used in the voxel model. It ensures exactly 256 colors are
    provided by padding with transparent black if necessary.

    Args:
        colors: List of color definitions, each with [r, g, b, a] values
        parent: Optional parent structure for the chunk

    Returns:
        Vox.RgbaChunk: A configured RGBA chunk with color data
    """
    colors = colors + [[0, 0, 0, 0xFF]] * (256 - len(colors))
    RGBA = Vox.RgbaChunk()
    RGBA.colors = [gen_color(color, parent=RGBA) for color in colors]
    RGBA._parent = parent
    return RGBA
