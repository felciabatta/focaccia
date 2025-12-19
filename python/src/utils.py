"""Utility functions for CBC"""

import os
from datetime import datetime

from delta.imgops import read_reshape

DIR_DEFAULT = "~/Desktop/MM-Images"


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


def get_latest_log_file(parent_dir=DIR_DEFAULT, date=None):
    """Get the latest log file for given date (YYYY-MM-DD).

    If date is None, use today's date.
    """
    date = datetime.now().strftime("%Y-%m-%d") if date is None else date
    files = os.listdir(parent_dir)
    logs = [f for f in files if f.startswith(date) and f.endswith(".csv")]
    logs.sort(reverse=True)  # latest log first
    return os.path.join(parent_dir, logs[0]) if logs else None
