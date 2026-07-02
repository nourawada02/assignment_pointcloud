from pathlib import Path

from pointcloud_io import load_pointcloud, validate_pointcloud, print_pointcloud_summary
from processing import center, voxel_downsample, remove_statistical_outliers
from utils import interactive_viewer


base_dir = Path(__file__).resolve().parent.parent
ply_path = base_dir / "data" / "scene.ply"

pc = load_pointcloud(str(ply_path))
validate_pointcloud(pc)

print("Original:")
print_pointcloud_summary(pc)

pc = center(pc)

pc = voxel_downsample(pc, 0.05)

pc = remove_statistical_outliers(pc)

validate_pointcloud(pc)

print("\nAfter processing:")
print_pointcloud_summary(pc)

interactive_viewer(pc)