import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    # Package directories
    pkg_ntu_robotsim = get_package_share_directory('ntu_robotsim')
    pkg_odom_tf = get_package_share_directory('odom_to_tf_ros2')
    pkg_octomap_server = get_package_share_directory('octomap_server2')

    # ntu_robotsim launch files
    launch_cwmaze = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_ntu_robotsim, 'launch', 'cwmaze.launch.py')
        )
    )

    launch_single_robot_sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_ntu_robotsim, 'launch', 'single_robot_sim.launch.py')
        )
    )

    launch_spawn_robot = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_ntu_robotsim, 'launch', 'spawn_robot.launch.py')
        )
    )

    # Odom to TF
    launch_odom_tf = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_odom_tf, 'launch', 'atlas_odom_to_tf.launch.py')
        )
    )

    # Octomap server
    launch_octomap = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_octomap_server, 'launch', 'octomap_server_launch.py')
        )
    )
    run_rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen'
    )


    return LaunchDescription([
        launch_cwmaze,
        launch_single_robot_sim,
        launch_spawn_robot,
        launch_odom_tf,
    	run_rviz,
        launch_octomap,
    ])
