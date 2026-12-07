import launch
from launch_ros.actions import ComposableNodeContainer
from launch_ros.descriptions import ComposableNode


def generate_launch_description():
    """Generate launch description with multiple components."""
    return launch.LaunchDescription([
        ComposableNodeContainer(
            name='front_camera_container',
            namespace='',
            package='rclcpp_components',
            executable='component_container',
            composable_node_descriptions=[
                ComposableNode(
                    package='v4l2_camera',
                    plugin='v4l2_camera::V4L2Camera',
                    name='v4l2_camera_front',
                    remappings=[('/image_raw', '/camera_front/image_raw'),
                                 ('/camera_info', '/camera_front/camera_info'),
                                 ('/image_raw/compressed', '/camera_front/image_raw/compressed'),
                                 ('/image_raw/compressedDepth', '/camera_front/image_raw/compressedDepth'),
                                 ('/image_raw/theora', '/camera_front/image_raw/theora')],
                    parameters=[{
                        "camera_info_url": "file:///home/carpc/Software/Test_builds/calibration_data/front/ost.yaml",
                        "use_sensor_data_qos": False,
                        "publish_rate": -1.0,
                        "use_v4l2_buffer_timestamps": False,
                        "use_image_transport": True,
                        "hardware_id": "front_camera",
                        "video_device" : "/dev/video105",}],
                    extra_arguments=[{'use_intra_process_comms': True}]),
                ComposableNode(
                    package='accelerated_image_processor_ros',
                    plugin='accelerated_image_processor::ros::ImgProcNode',
                    name='image_proc',
                    remappings=[('/image_raw', '/camera_front/image_raw'),
                                ('/camera_info', '/camera_front/camera_info'),
                                 ('/image_raw/compressed', '/camera_front/image_raw/compressed'),
                                 ('/image_rect', '/camera_front/image_rect'),
                                 ('/image_rect/compressed', '/camera_front/image_rect/compressed'),
                                 ('image_rect/camera_info', '/camera_front/image_rect/camera_info'),
                                 ],
                    parameters=[{'max_task_length': 5,
                                'rectifier.do_rectify': True,
                                'rectifier.alpha': 0.0,
                                'compressor.type': 'jpeg',
                                'compressor.quality': 80,
                                "rect_impl": "npp",}],
                    extra_arguments=[{'use_intra_process_comms': True}])
            ],
            output='both',
        ),
    ])