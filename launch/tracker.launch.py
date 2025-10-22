from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    return LaunchDescription([
        Node(package='robot_tracker', executable='position_publisher', output='screen'),
        Node(package='robot_tracker', executable='goal_monitor', output='screen'),
    ])
