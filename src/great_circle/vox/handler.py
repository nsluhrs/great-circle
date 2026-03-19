import functools
from collections import Counter

import numpy as np
from anytree import Node, RenderTree
from kaitaistruct import KaitaiStream

from great_circle.vox.vox import Vox


# from PrettyPrint import PrettyPrintTree
def read_vox_file(file):
    with KaitaiStream(open(file, "rb")) as _io:
        v = Vox(_io)
        v._read()

    return v


def _get_chunks_of_type(vox_parsed, chunk_ids):
    if isinstance(chunk_ids, str):
        chunk_ids = [chunk_ids]

    return [
        chunk
        for chunk in vox_parsed.main.children.chunks
        if chunk.chunk_id in chunk_ids
    ]


def _read_SIZE_XYZI_pairs(vox_parsed):
    pairs = []

    parts = [
        chunk
        for chunk in vox_parsed.main.children.chunks
        if chunk.chunk_id in ["SIZE", "XYZI"]
    ]
    assert len(parts) % 2 == 0
    pairs = list(zip(parts[::2], parts[1::2]))
    return pairs


def r_val_to_mat(r_val):
    fre = 0b00000011 & r_val
    sre = (0b00001100 & r_val) >> 2
    frs = (0b00010000 & r_val) >> 4
    srs = (0b00100000 & r_val) >> 5
    trs = (0b01000000 & r_val) >> 6
    mat = np.zeros((3, 3), dtype=np.int8)
    mat[0, fre] = 1 - 2 * frs
    mat[1, sre] = 1 - 2 * srs
    mat[2, 0] = 1 - 2 * trs
    return mat


class DictWrapper:
    def __init__(self, dict_obj: Vox.Dict):
        self.dict = {}
        for entry in dict_obj.entries:
            key = entry.key.buffer
            value = entry.value.buffer
            match key:
                case "r_":
                    value = r_val_to_mat(int(value))
            self.dict[key] = value

    def __repr__(self):
        return str(self.dict)


class ChunkWrapper:
    def __init__(self, chunk: Vox.Chunk):
        self.chunk_id = chunk.chunk_id
        self.chunk = chunk
        self.children_size = self.chunk.children_size
        self.content_size = self.chunk.content_size

    def get_children(self):
        return self.chunk.children.chunks

    def get_child_types(self):
        return Counter([child.chunk_id for child in self.get_children()])

    def __repr__(self):
        res = f"{self.chunk_id}"
        match self.chunk_id:
            case "MAIN":
                res += f" {self.get_child_types()}"
            case "XYZI":
                res += f" num_voxels: {self.chunk.content.num_voxels}"
            case "nTRN":
                pass
            case "nSHP":
                pass
            case _:
                if self.chunk.content:
                    vals = {}
                    for k, v in self.chunk.content.__dict__.items():
                        if k.startswith("_"):
                            continue
                        if isinstance(v, list):
                            if len(v) > 5:
                                v = f"{len(v)} values"
                        vals[k] = v

                    res += f"{vals}"

        return res


class VoxWrapper:
    def __init__(self, vox_file):
        self.file_path = vox_file
        self.root = read_vox_file(vox_file)
        if self._get_chunks_of_type(["nTRN", "nSHP", "nGRP"]):
            self.get_chunk_by_node_id(0)
        else:
            self.chunks_by_node_id = {}

    def _get_chunks_of_type(self, chunk_ids):
        if isinstance(chunk_ids, str):
            chunk_ids = [chunk_ids]
        return [
            chunk
            for chunk in self.root.main.children.chunks
            if chunk.chunk_id in chunk_ids
        ]

    def _read_SIZE_XYZI_pairs(self):
        parts = _get_chunks_of_type(["XYZI", "SIZE"])
        assert len(parts) % 2 == 0
        pairs = list(zip(parts[::2], parts[1::2]))
        return pairs

    def get_chunk_by_node_id(self, node_id):
        if not hasattr(self, "chunks_by_node_id"):
            chunks_by_node_id = {
                chunk.content.node_id: chunk
                for chunk in self._get_chunks_of_type(["nTRN", "nSHP", "nGRP"])
            }
            self.chunks_by_node_id = chunks_by_node_id
        return self.chunks_by_node_id[node_id]

    def print_scene_graph(self, dot_loc="vox_graph.dot"):
        # dg=graphviz.Digraph('chunk_node_tree')
        at_nodes = {}
        for nid in self.chunks_by_node_id:
            # dg.node(str(nid),self._print_tree_value_helper(self.get_chunk_by_node_id(nid)))
            at_nodes[nid] = Node(
                name=self._print_tree_value_helper(self.get_chunk_by_node_id(nid))
            )
        for nid in self.chunks_by_node_id:
            for child_id in self._print_tree_child_helper(
                self.get_chunk_by_node_id(nid)
            ):
                # dg.edge(str(nid),str(child_id))
                at_nodes[child_id].parent = at_nodes[nid]

        # dg.save('vox_graph.dot')
        for pre, fill, node in RenderTree(at_nodes[0]):
            print(pre + node.name)
        # pt = PrettyPrintTree(self._print_tree_child_helper,
        #                     self._print_tree_value_helper)
        # pt(root_node)
        # assumes root node is always id 0
        pass

    def _print_tree_child_helper(self, node_chunk):
        if hasattr(node_chunk.content, "child_node_id"):
            return [node_chunk.content.child_node_id]
        elif hasattr(node_chunk.content, "child_node_ids"):
            return node_chunk.content.child_node_ids
        else:
            return []

    def _print_tree_value_helper(self, node_chunk):

        # chunk_dict=DictWrapper(node_chunk.content.node_attributes)
        val = f"{node_chunk.chunk_id}: "
        match node_chunk.chunk_id:
            case "nSHP":
                model_ids = []
                for model in node_chunk.content.models:
                    model_ids.append(model.model_id)
                val += f"{model_ids=}"
            case "nTRN":
                val += f"{DictWrapper(node_chunk.content.frames[0])}"

        return val

    @functools.cached_property
    def model_transforms(self):
        model_transforms = {}
        trn_stack = []
        root_trn = self.chunks_by_node_id[0]
        trn_stack.append(DictWrapper(root_trn.content.frames[0]).dict)

        def walker(node, trn_stack=[]):
            if node.chunk_id == "nTRN":
                transform = DictWrapper(node.content.frames[0])
                # print(transform)
                trn_stack = trn_stack + [transform.dict]
            if node.chunk_id in ["nTRN", "nGRP"]:
                # print(self._print_tree_value_helper(node))
                for child_id in self._print_tree_child_helper(node):
                    walker(self.get_chunk_by_node_id(child_id), trn_stack=trn_stack)
            if node.chunk_id == "nSHP":
                for model in node.content.models:
                    model_transforms[model.model_id] = trn_stack
                return

        walker(root_trn)
        return model_transforms

    def _get_model_data_from_chunk(self, xyzi_chunk):
        return np.array(
            [[v.x, v.y, v.z, v.color_index] for v in xyzi_chunk.content.voxels]
        )

    def _get_adjusted_data_for_model(self, model_id):
        pos = self._get_model_data_from_chunk(
            self._get_chunks_of_type(["XYZI"])[model_id]
        )[:, :3]
        color_idx = self._get_model_data_from_chunk(
            self._get_chunks_of_type(["XYZI"])[model_id]
        )[:, 3:]
        for trn in self.model_transforms[model_id]:
            if "_t" in trn:
                pos += np.array([int(c) for c in trn["_t"].split()])
                # print(np.array([int(c) for c in trn['_t'].split()]))
            if "_r" in trn:
                pos = pos @ r_val_to_mat(int(trn["r_"]))
        return np.hstack([pos, color_idx])

    def _get_model_offset(self, model_index):
        pass
