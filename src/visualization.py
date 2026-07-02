import numpy as np
import open3d as o3d

from processing import center, voxel_downsample
from utils import (
    make_open3d_cloud,
    update_open3d_cloud,
    print_controls,
    print_status,
)

def visualize_rgb(pc: dict) -> None:
    cloud = o3d.geometry.PointCloud()

    cloud.points = o3d.utility.Vector3dVector(pc["points"])
    cloud.colors = o3d.utility.Vector3dVector(pc["colors"])

    o3d.visualization.draw_geometries([cloud])




def color_by_semantic_label(labels):
    labels = labels.reshape(-1)
    colors = np.zeros((len(labels),3))
    unique_labels = np.unique(labels)

    for label in unique_labels:
        np.random.seed(label)
        color = np.random.rand(3)

        colors[labels == label] = color

    return colors

def visualize_semantic(pc: dict) -> None:
    cloud = o3d.geometry.PointCloud()

    cloud.points = o3d.utility.Vector3dVector(pc["points"])
    colors = color_by_semantic_label(pc["semantic_labels"])
    cloud.colors = o3d.utility.Vector3dVector(colors)

    o3d.visualization.draw_geometries([cloud])




def color_by_instance_id(instance_ids):
    instance_ids = instance_ids.reshape(-1)

    colors = np.zeros((len(instance_ids), 3))

    unique_instances = np.unique(instance_ids)

    for instance_id in unique_instances:
        np.random.seed(int(instance_id))
        color = np.random.rand(3)

        colors[instance_ids == instance_id] = color

    return colors

def visualize_instance(pc: dict) -> None:
    cloud = o3d.geometry.PointCloud()

    cloud.points = o3d.utility.Vector3dVector(pc["points"])

    colors = color_by_instance_id(pc["instance_ids"])
    cloud.colors = o3d.utility.Vector3dVector(colors)

    o3d.visualization.draw_geometries([cloud])



def show_only_class(pc: dict, labels, class_id: int) -> dict:
    labels = labels.reshape(-1)

    mask = labels == class_id

    return {
        "points": pc["points"][mask],
        "colors": pc["colors"][mask],
        "semantic_labels": pc["semantic_labels"][mask],
        "instance_ids": pc["instance_ids"][mask],
    }
def visualize_pointcloud(pc: dict) -> None:
    cloud = o3d.geometry.PointCloud()

    cloud.points = o3d.utility.Vector3dVector(pc["points"])
    cloud.colors = o3d.utility.Vector3dVector(pc["colors"])

    o3d.visualization.draw_geometries([cloud])