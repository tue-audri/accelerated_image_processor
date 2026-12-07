
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import ComposableNodeContainer, LoadComposableNodes, Node
from launch_ros.descriptions import ComposableNode
from ament_index_python.packages import get_package_share_directory
import os

        
camera_configs = [
    {"name": "front_middle", "namespace": "/sensing/camera/", "path": 'config/camera_front_middle/camera_front_middle.yaml'},
    {"name": "front_left", "namespace": "/sensing/camera/", "path": "config/camera_front_left/camera_front_left.yaml"},
    {"name": "front_right", "namespace": "/sensing/camera/", "path": "config/camera_front_right/camera_front_right.yaml"},
    {"name": "rear_middle", "namespace": "/sensing/camera/", "path": "config/camera_rear_middle/camera_rear_middle.yaml"},
    {"name": "rear_right", "namespace": "/sensing/camera/", "path": "config/camera_rear_right/camera_rear_right.yaml"},
    {"name": "rear_left", "namespace": "/sensing/camera/", "path": "config/camera_rear_left/camera_rear_left.yaml"},

]
def generate_launch_description():
    composable_node_containers = []
    for config in camera_configs:       
        composable_node_containers.append(ComposableNodeContainer(
        name=f'v4l2_camera_container_{config["name"]}',
        namespace='',
        package='rclcpp_components',
        parameters=[{'thread_num' : 4}],
        executable='component_container_mt',
        composable_node_descriptions=[ComposableNode(
            package="v4l2_camera",
            plugin="v4l2_camera::V4L2Camera",
            name=f'v4l2_camera_{config["name"]}',
            namespace=config["namespace"],
            remappings=[
                ("image_raw", f"{config['name']}/image_raw"),
                ("image_raw/compressed", f"{config['name']}/image_raw/compressed"),
                ("image_raw/compressedDepth", f"{config['name']}/image_raw/compressedDepth"),
                ("image_raw/theora", f"{config['name']}/image_raw/theora"),
                ("camera_info", f"{config['name']}/camera_info"),
            ],
            parameters=[os.path.join(get_package_share_directory("accelerated_image_processor"), config["path"])],
            extra_arguments=[{"use_intra_process_comms": True}],
        ),
        ComposableNode(
            package='accelerated_image_processor_ros',
            plugin='accelerated_image_processor::ros::ImgProcNode',
            name=f'image_proc_{config["name"]}',
            remappings=[('/image_raw', f"{config['namespace']}{config['name']}/image_raw"),
                        ('/camera_info', f"{config['namespace']}{config['name']}/camera_info"),
                            ('/image_raw/compressed', f"{config['namespace']}{config['name']}/image_raw/compressed"),
                            ('/image_rect', f"{config['namespace']}{config['name']}/image_rect"),
                            ('/image_rect/compressed', f"{config['namespace']}{config['name']}/image_rect/compressed"),
                            ('image_rect/camera_info', f"{config['namespace']}{config['name']}/image_rect/camera_info"),
                            ],
            parameters=[{'max_task_length': 6,
                        'rectifier.do_rectify': True,
                        'rectifier.alpha': 0.0,
                        'compressor.type': 'jpeg',
                        'compressor.quality': 80,
                        "rect_impl": "npp",}],
            extra_arguments=[{'use_intra_process_comms': True}])],
        output='both',
        ))              

    return LaunchDescription(composable_node_containers)