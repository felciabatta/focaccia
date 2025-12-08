"""Utility functions for CBC"""

import os

from delta.imgops import read_reshape


def are_imgs_present(path_folder, img_names):
    imgs = []
    for img_name in img_names:
        full_path = os.path.join(path_folder, img_name)
        if os.path.isfile(full_path):
            img = read_reshape(
                full_path, target_size=(512, 512), order=1, method="resize"
            )
            imgs.append(img)
        else:
            return False, None
    return True, imgs


def is_image_present(path_folder, img_name):
    full_path = os.path.join(path_folder, img_name)
    if os.path.isfile(full_path):
        return True, full_path
    return False, None


def get_img_name(id_pos, interval_index, channel=0):
    return f"Position{id_pos:03d}--t{interval_index:02d}--C0{channel}.tif"
