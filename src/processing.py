import numpy as np
import open3d as o3d

def scale(pc, factor: float):
    new_pc = pc.copy()
    new_pc["points"] = pc["points"] * factor
    return new_pc

def translate(pc, offset: np.ndarray):
    new_pc = pc.copy()
    new_pc["points"] = pc["points"] + offset
    return new_pc


def center(pc):
    new_pc = pc.copy()
    centroid = np.mean(pc["points"],axis =0)
    new_pc["points"] = pc["points"] - centroid
    return new_pc

def crop_axis_aligned(pc, min_bound, max_bound):
    points = pc["points"]

    mask = (
        (points[:,0] >= min_bound[0]) & (points[:,0]<= max_bound[0]) &
        (points[:,1] >= min_bound[1]) & (points[:,1]<= max_bound[1]) &
        (points[:,2] >= min_bound[2]) & (points[:,2]<= max_bound[2]) 
    )

    return {
        "points" : pc["points"][mask],
        "colors" : pc["colors"][mask],
        "semantic_labels" : pc["semantic_labels"][mask],
        "instance_ids" : pc["instance_ids"][mask],
    }


def voxel_downsample(pc, voxel_size: float):
    points = pc["points"]
    kept_indices = []
    used_voxels = set()

    for i, point in enumerate(points):
        voxel = tuple((point // voxel_size).astype(int))

        if voxel not in used_voxels:
            used_voxels.add(voxel)
            kept_indices.append(i)

    return {
        "points": pc["points"][kept_indices],
        "colors": pc["colors"][kept_indices],
        "semantic_labels": pc["semantic_labels"][kept_indices],
        "instance_ids": pc["instance_ids"][kept_indices],
    }


def uniform_downsample(pc, every_k_points: int):
    indices = np.arrange(0, pc["points"].shape[0], every_k_points)
    return {
        "points": pc["points"][indices],
        "colors": pc["colors"][indices],
        "semantic_labels": pc["semantic_labels"][indices],
        "instance_ids": pc["instance_ids"][indices],
    }


def remove_statistical_outliers(pc: dict, nb_neighbors=20, std_ratio=2.0) -> dict:
    cloud = o3d.geometry.PointCloud()
    cloud.points = o3d.utility.Vector3dVector(pc["points"])

    _, indices = cloud.remove_statistical_outlier(
        nb_neighbors=nb_neighbors,
        std_ratio=std_ratio
    )

    return {
        "points": pc["points"][indices],
        "colors": pc["colors"][indices],
        "semantic_labels": pc["semantic_labels"][indices],
        "instance_ids": pc["instance_ids"][indices],
    }
