import numpy as np
import open3d as o3d

from processing import center, voxel_downsample, crop_axis_aligned


def make_colors(pc: dict, mode: str):
    if mode == "rgb":
        colors = pc["colors"].copy()

        if len(colors) > 0 and colors.max() > 1:
            colors = colors / 255.0

        return colors

    if mode == "semantic":
        ids = pc["semantic_labels"].reshape(-1)

    elif mode == "instance":
        ids = pc["instance_ids"].reshape(-1)

    else:
        raise ValueError("Unknown mode")

    colors = np.zeros((len(ids), 3))

    for id_value in np.unique(ids):
        color = np.array([
            ((id_value * 37) % 255) / 255,
            ((id_value * 67) % 255) / 255,
            ((id_value * 97) % 255) / 255,
        ])

        colors[ids == id_value] = color

    return colors


def make_cloud(pc: dict, mode: str):
    cloud = o3d.geometry.PointCloud()

    cloud.points = o3d.utility.Vector3dVector(pc["points"])
    cloud.colors = o3d.utility.Vector3dVector(make_colors(pc, mode))

    return cloud


def interactive_viewer(pc: dict):
    original_pc = pc

    state = {
        "pc": pc,
        "mode": "rgb",
        "downsample": False,
        "voxel_size": 0.05,
        "crop": False,
        "crop_center": np.mean(pc["points"], axis=0),
        "crop_size": 30.0,
    }

    vis = o3d.visualization.VisualizerWithKeyCallback()
    vis.create_window("Point Cloud Viewer")

    cloud = make_cloud(pc, state["mode"])
    vis.add_geometry(cloud)

    def get_current_pc():
        current_pc = state["pc"]

        if state["crop"]:
            half = state["crop_size"] / 2
            min_bound = state["crop_center"] - half
            max_bound = state["crop_center"] + half

            current_pc = crop_axis_aligned(current_pc, min_bound, max_bound)

        if state["downsample"]:
            current_pc = voxel_downsample(current_pc, state["voxel_size"])

        return current_pc

    def refresh():
        current_pc = get_current_pc()

        new_cloud = make_cloud(current_pc, state["mode"])

        vis.clear_geometries()
        vis.add_geometry(new_cloud, reset_bounding_box=True)
        vis.update_renderer()

        print(
            "Mode:", state["mode"],
            "| Points:", current_pc["points"].shape[0],
            "| Downsample:", state["downsample"],
            "| Voxel:", round(state["voxel_size"], 3),
            "| Crop:", state["crop"],
            "| Crop size:", round(state["crop_size"], 2)
        )

        return False

    def rgb(vis):
        state["mode"] = "rgb"
        return refresh()

    def semantic(vis):
        state["mode"] = "semantic"
        return refresh()

    def instance(vis):
        state["mode"] = "instance"
        return refresh()

    def toggle_downsample(vis):
        state["downsample"] = not state["downsample"]
        return refresh()

    def bigger_voxel(vis):
        state["voxel_size"] *= 1.5
        return refresh()

    def smaller_voxel(vis):
        state["voxel_size"] /= 1.5
        return refresh()

    def toggle_crop(vis):
        state["crop"] = not state["crop"]
        return refresh()

    def smaller_crop(vis):
        state["crop_size"] *= 0.8
        return refresh()

    def bigger_crop(vis):
        state["crop_size"] *= 1.2
        return refresh()

    def move_x_left(vis):
        state["crop_center"][0] -= 2
        return refresh()

    def move_x_right(vis):
        state["crop_center"][0] += 2
        return refresh()

    def move_y_down(vis):
        state["crop_center"][1] -= 2
        return refresh()

    def move_y_up(vis):
        state["crop_center"][1] += 2
        return refresh()

    def move_z_down(vis):
        state["crop_center"][2] -= 2
        return refresh()

    def move_z_up(vis):
        state["crop_center"][2] += 2
        return refresh()

    def center_cloud(vis):
        state["pc"] = center(state["pc"])
        state["crop_center"] = np.mean(state["pc"]["points"], axis=0)
        return refresh()

    def reset(vis):
        state["pc"] = original_pc
        state["mode"] = "rgb"
        state["downsample"] = False
        state["voxel_size"] = 0.05
        state["crop"] = False
        state["crop_center"] = np.mean(original_pc["points"], axis=0)
        state["crop_size"] = 30.0
        return refresh()

    vis.register_key_callback(ord("1"), rgb)
    vis.register_key_callback(ord("2"), semantic)
    vis.register_key_callback(ord("3"), instance)

    vis.register_key_callback(ord("D"), toggle_downsample)
    vis.register_key_callback(ord("="), bigger_voxel)
    vis.register_key_callback(ord("-"), smaller_voxel)

    vis.register_key_callback(ord("X"), toggle_crop)
    vis.register_key_callback(ord("["), smaller_crop)
    vis.register_key_callback(ord("]"), bigger_crop)

    vis.register_key_callback(ord("J"), move_x_left)
    vis.register_key_callback(ord("L"), move_x_right)
    vis.register_key_callback(ord("K"), move_y_down)
    vis.register_key_callback(ord("I"), move_y_up)
    vis.register_key_callback(ord("U"), move_z_down)
    vis.register_key_callback(ord("O"), move_z_up)

    vis.register_key_callback(ord("C"), center_cloud)
    vis.register_key_callback(ord("R"), reset)

    print("Controls:")
    print("1 = RGB")
    print("2 = Semantic")
    print("3 = Instance")
    print("D = Downsample on/off")
    print("= = Bigger voxel")
    print("- = Smaller voxel")
    print("X = Crop on/off")
    print("[ = Smaller crop")
    print("] = Bigger crop")
    print("J/L = Move crop in X")
    print("K/I = Move crop in Y")
    print("U/O = Move crop in Z")
    print("C = Center")
    print("R = Reset")

    vis.run()
    vis.destroy_window()