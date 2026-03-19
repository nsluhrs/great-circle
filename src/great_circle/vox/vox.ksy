meta:
  id: vox
  title: MagicaVoxel VOX file
  file-extension: vox
  endian: le

seq:
  - id: magic
    contents: "VOX "
  - id: version
    type: u4
  - id: main
    type: chunk

types:
  chunk:
    seq:
      - id: chunk_id
        type: str
        encoding: ASCII

        size: 4
      - id: content_size
        type: u4
      - id: children_size
        type: u4
      - id: content
        size: content_size
        type:
          switch-on: chunk_id
          cases:
            '"SIZE"': size_chunk
            '"XYZI"': xyzi_chunk
            '"RGBA"': rgba_chunk
            '"nTRN"': ntrn_chunk
            '"nSHP"': nshp_chunk
            '"nGRP"': ngrp_chunk
            '"LAYR"': layr_chunk
            '"MATL"': matl_chunk
            '"rOBJ"': robj_chunk

      - id: children
        size: children_size
        type: chunk_list
        # repeat: eos
        if: children_size > 0
        
  size_chunk:
    seq:
      - id: size_x
        type: u4
      - id: size_y
        type: u4
      - id: size_z
        type: u4

  xyzi_chunk:
    seq:
      - id: num_voxels
        type: u4
      - id: voxels
        type: voxel
        repeat: expr
        repeat-expr: num_voxels

#  frames:
#    seq:
#      - id: frame
#        type: dict
  layr_chunk:
    seq:
      - id: layer_id
        type: u4
      - id: layer_attribute
        type: dict
      - id: reserved
        contents: [0xff,0xff,0xff,0xff]
  chunk_list:
    seq:
      - id: chunks
        type: chunk
        repeat: eos
  ntrn_chunk:
    seq:
      - id: node_id
        type: u4
      - id: node_attributes
        type: dict
      - id: child_node_id
        type: u4
      - id: reserved
        contents: [0xff,0xff,0xff,0xff]
      - id: layer_id
        type: u4
      - id: num_frames
        type: u4
      - id: frames
        type: dict
        repeat: expr
        repeat-expr: num_frames
  ngrp_chunk:
    seq:
      - id: node_id
        type: u4
      - id: node_attributes
        type: dict
      - id: num_child_nodes
        type: u4
      - id: child_node_ids
        type: u4
        repeat: expr
        repeat-expr: num_child_nodes
  nshp_chunk:
    seq:
      - id: node_id
        type: u4
      - id: node_attributes
        type: dict
      - id: num_models
        type: u4
      - id: models
        type: model
        repeat: expr
        repeat-expr: num_models
  model:
    seq:
      - id: model_id
        type: u4
      - id: model_attributes
        type: dict
  matl_chunk:
    seq:
      - id: material_id
        type: u4
      - id: material_properties
        type: dict
  robj_chunk:
    seq:
      - id: rendering_attributes
        type: dict
  voxel:
    seq:
      - id: x
        type: u1
      - id: y
        type: u1
      - id: z
        type: u1
      - id: color_index
        type: u1
      
  color:
    seq:
      - id: r
        type: u1
      - id: g
        type: u1
      - id: b
        type: u1
      - id: a
        type: u1
  rgba_chunk:
    seq:
      - id: colors
        type: color
        repeat: expr
        repeat-expr: 256
  imap_chunk:
    seq:
      - id: palette_idx_association
        type: u4
        repeat: expr
        repeat-expr: 256        
  

  dict:
    seq:
      - id: num_pairs
        type: u4
      - id: entries
        type: dict_entry
        repeat: expr
        repeat-expr: num_pairs
  dict_entry:
    seq:
      - id: key
        type: string
      - id: value
        type: string
         
  string:
    seq:
      - id: buffer_size
        type: u4
      - id: buffer
        type: str
        encoding: ASCII
        size: buffer_size