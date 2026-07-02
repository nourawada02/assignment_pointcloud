import numpy as np 
import open3d as o3d 

def load_pointcloud(path: str) -> dict:

    
    pcd = o3d.t.io.read_point_cloud(str(path))
    
    points = pcd.point["positions"].numpy()
    colors = pcd.point["colors"].numpy()
    semantic_labels = pcd.point["label"].numpy()
    instance_ids = pcd.point ["instance"].numpy()

    
    semantic_labels = semantic_labels.reshape(-1, 1)
    instance_ids = instance_ids.reshape(-1, 1) 

    return {
        "points": points,
        "colors": colors,
        "semantic_labels": semantic_labels,
        "instance_ids": instance_ids,
    }  


def validate_pointcloud(pc : dict)-> None:
    points = pc["points"]
    colors = pc["colors"]
    semantic_labels = pc["semantic_labels"]
    instance_ids = pc["instance_ids"]

#check shapes

    if points.ndim != 2 or points.shape[1] != 3:
        raise ValueError("points must have shape (N, 3)")

    if colors.ndim != 2 or colors.shape[1] != 3:
        raise ValueError("colors must have shape (N, 3)")
    
    if semantic_labels.ndim != 2 or semantic_labels.shape[1] != 1:
        raise ValueError("semantic_labels must have shape (N, 1)")
    
    if instance_ids.ndim != 2 or instance_ids.shape[1] != 1:
        raise ValueError("instance_ids must have shape (N, 1)")
    
#check if they have same number

    n = points.shape[0]

    if colors.shape[0] != n:
        raise ValueError("colors and points do not have the same length")

    if semantic_labels.shape[0] != n:
        raise ValueError("semantic_labels and points do not have the same length")

    if instance_ids.shape[0] != n:
        raise ValueError("instance_ids and points do not have the same length")
    
# Check NaN values

    if np.isnan(points).any():
        raise ValueError("points contain NaN values")

    if np.isnan(colors).any():
        raise ValueError("colors contain NaN values")

    if np.isnan(semantic_labels).any():
        raise ValueError("semantic_labels contain NaN values")

    if np.isnan(instance_ids).any():
        raise ValueError("instance_ids contain NaN values")
    
#print summary

def print_pointcloud_summary(pc:dict)-> None:
    points = pc["points"]
    semantic_labels = pc["semantic_labels"]
    instance_ids = pc["instance_ids"]
    
    print(f"Points: {points.shape[0]}")
    print(f"unique semantic labels: {len(np.unique(semantic_labels))}")
    print(f"Unique instances: {len(np.unique(instance_ids))}")

    




        

