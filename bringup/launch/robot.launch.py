import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node, ComposableNodeContainer
from launch_ros.descriptions import ComposableNode
from launch.substitutions import Command

def generate_launch_description():

    # --- Paths ---
    description_pkg = get_package_share_directory('description')
    xacro_file = os.path.join(description_pkg, 'urdf', 'robot.urdf.xacro')
    
    bringup_pkg = get_package_share_directory('bringup')
    ekf_config_path = os.path.join(bringup_pkg, 'config', 'ekf.yaml')

    # Path to the LiDAR YAML you just shared
    # Assuming the package name is ldlidar_node
    lidar_config_path = os.path.join(
        get_package_share_directory('ldlidar_node'),
        'params',
        'ldlidar.yaml'
    )

    # --- Nodes ---
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': Command(['xacro ', xacro_file])}]
    )

    # LiDAR Container using the YAML file
    lidar_container = ComposableNodeContainer(
        name='ldlidar_container',
        namespace='',
        package='rclcpp_components',
        executable='component_container_isolated',
        composable_node_descriptions=[
            ComposableNode(
                package='ldlidar_component',
                plugin='ldlidar::LdLidarComponent',
                name='ldlidar_node',
                # This loads the nested structure from your YAML file
                parameters=[lidar_config_path], 
                extra_arguments=[{'use_intra_process_comms': True}]
            )
        ],
        output='screen',
    )

    lifecycle_manager = Node(
        package='nav2_lifecycle_manager',
        executable='lifecycle_manager',
        name='lifecycle_manager_robot',
        output='screen',
        parameters=[{
            'autostart': True,
            'node_names': ['ldlidar_node']
        }]
    )

    imu_filter = Node(
        package='imu_filter_madgwick',
        executable='imu_filter_madgwick_node',
        name='imu_filter',
        output='screen',
        parameters=[{
            'use_mag': False,
            'publish_tf': False,
            'world_frame': 'enu',
            'gain': 0.01
        }],
        remappings=[
            ('imu/data_raw', '/esp32/imu_raw'),
            ('imu/data', '/imu/data')
        ]
    )

    ekf_node = Node(
        package='robot_localization',
        executable='ekf_node',
        name='ekf_filter_node',
        output='screen',
        parameters=[ekf_config_path],
        remappings=[('odometry/filtered', '/odom')]
    )

    return LaunchDescription([
        robot_state_publisher,
        lidar_container,
        lifecycle_manager,
        imu_filter,
        ekf_node
    ])