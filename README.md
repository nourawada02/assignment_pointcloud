# Assignment 1 – Point Cloud Processing & Interactive Visualization

This project loads and processes a `.ply` point cloud using Python, Open3D, and NumPy. The point cloud contains XYZ coordinates, RGB colors, semantic labels, and instance IDs.

## Folder Structure

```text
assignment_pointcloud/
│
├── data/
│   └── scene.ply
│
├── src/
│   ├── pointcloud_io.py
│   ├── processing.py
│   ├── visualization.py
│   ├── utils.py
│   └── main.py
│
└── README.md
```

## Requirements

Install the needed libraries:

```bash
pip install open3d numpy
```

If Open3D does not work with your default Python version, use Python 3.12:

```bash
py -3.12 -m pip install open3d numpy
```

## Data File

The point cloud file should be placed here:

```text
data/scene.ply
```

The `.ply` file should contain these fields:

```text
x, y, z
red, green, blue
label
instance
```

In the code, these are loaded as:

```python
points
colors
semantic_labels
instance_ids
```

## Part 1 – Loading and Validation

The file `pointcloud_io.py` contains functions to load and check the point cloud.

Main functions:

```python
load_pointcloud(path)
validate_pointcloud(pc)
print_pointcloud_summary(pc)
```

The point cloud is stored as a dictionary:

```python
{
    "points": ...,           # shape (N, 3)
    "colors": ...,           # shape (N, 3)
    "semantic_labels": ...,  # shape (N, 1)
    "instance_ids": ...,     # shape (N, 1)
}
```

Validation checks that all arrays have the correct shapes, the same number of points, and no invalid values.

## Part 2 – Processing

The file `processing.py` contains basic point cloud operations.

Implemented functions:

```python
scale(pc, factor)
translate(pc, offset)
center(pc)
crop_axis_aligned(pc, min_bound, max_bound)
uniform_downsample(pc, every_k_points)
voxel_downsample(pc, voxel_size)
remove_statistical_outliers(pc)
```

### Transformations

`scale()` changes the size of the point cloud.

`translate()` moves the point cloud by an offset.

`center()` moves the point cloud so its centroid becomes close to `(0, 0, 0)`.

### Cropping

`crop_axis_aligned()` keeps only the points inside a 3D box.

### Downsampling

`uniform_downsample()` keeps every k-th point.

`voxel_downsample()` divides the space into small cubes and keeps one point from each cube.

### Outlier Removal

`remove_statistical_outliers()` removes isolated noisy points using Open3D.

## Part 3 – Visualization

The file `visualization.py` contains visualization functions.

Implemented modes:

```python
visualize_rgb(pc)
visualize_semantic(pc)
visualize_instance(pc)
show_only_class(pc, labels, class_id)
```

### RGB View

Shows the point cloud using its original colors.

### Semantic View

Colors points based on their semantic label. Points from the same class get the same color.

### Instance View

Colors points based on their instance ID. Points from the same object instance get the same color.

### Class Filtering

`show_only_class()` keeps only points that belong to one semantic class.

## Part 4 – Interactive Viewer

The interactive viewer is implemented in `utils.py` using Open3D keyboard callbacks.

Run the program, then use these keys inside the Open3D window:

| Key | Action |
|---|---|
| `1` | RGB view |
| `2` | Semantic view |
| `3` | Instance view |
| `D` | Enable/disable downsampling |
| `=` | Increase voxel size |
| `-` | Decrease voxel size |
| `X` | Enable/disable crop |
| `[` | Smaller crop box |
| `]` | Larger crop box |
| `J` / `L` | Move crop box in X |
| `K` / `I` | Move crop box in Y |
| `U` / `O` | Move crop box in Z |
| `C` | Center point cloud |
| `R` | Reset |

This allows switching between visualization modes, changing downsampling, adjusting voxel size, cropping, and resetting the scene.

## Part 5 – Final Pipeline

The final pipeline is in `main.py`:

```python
pc = load_pointcloud(path)
validate_pointcloud(pc)
pc = center(pc)
pc = voxel_downsample(pc, 0.05)
pc = remove_statistical_outliers(pc)
interactive_viewer(pc)
```

The pipeline loads the point cloud, validates it, centers it, downsamples it, removes outliers, and opens the interactive viewer.

## How to Run

From the project folder:

```bash
python src/main.py
```

Or from inside the `src` folder:

```bash
python main.py
```

Expected terminal output includes the number of points, semantic labels, and instances before and after processing.

## Notes

The code keeps points, colors, semantic labels, and instance IDs aligned during cropping, downsampling, and outlier removal. This is important because each point must keep its matching color, class label, and object ID.
