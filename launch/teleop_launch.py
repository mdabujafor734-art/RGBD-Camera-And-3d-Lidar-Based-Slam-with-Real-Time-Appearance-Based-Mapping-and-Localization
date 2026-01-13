import os
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    
    # Teleop Twist Keyboard Node
    teleop_keyboard = Node(
        package='teleop_twist_keyboard',
        executable='teleop_twist_keyboard',
        name='teleop_keyboard',
        output='screen',
        prefix='xterm -e',
        remappings=[
            ('cmd_vel', '/cmd_vel')
        ]
    )
    
    return LaunchDescription([
        teleop_keyboard
    ])
