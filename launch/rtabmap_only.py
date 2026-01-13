import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    
    declare_use_sim_time = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true',
        description='Use simulation time'
    )
    
    # RTAB-Map SLAM Node
    rtabmap_slam = Node(
        package='rtabmap_slam',
        executable='rtabmap',
        output='screen',
        parameters=[{
            'use_sim_time': use_sim_time,
            'subscribe_depth': True,
            'subscribe_rgb': True,
            'subscribe_scan_cloud': True,
            'subscribe_scan': False,
            'frame_id': 'base_link',
            'map_frame_id': 'map',
            'odom_frame_id': 'odom',
            'publish_tf': False,
            'approx_sync': True,
            'wait_for_transform': 0.5,
            'queue_size': 50,
            
            # RTAB-Map Core
            'Rtabmap/DetectionRate': '1',
            'Rtabmap/TimeThr': '0',
            'Mem/RehearsalSimilarity': '0.30',
            'Mem/NotLinkedNodesKept': 'false',
            'Mem/STMSize': '30',
            
            # RGBD
            'RGBD/Enabled': 'true',
            'RGBD/NeighborLinkRefining': 'true',
            'RGBD/ProximityBySpace': 'true',
            'RGBD/AngularUpdate': '0.01',
            'RGBD/LinearUpdate': '0.01',
            'RGBD/OptimizeFromGraphEnd': 'false',
            
            # Visual
            'Vis/MinInliers': '5',
            'Vis/MaxDepth': '8.0',
            'Vis/CorNNType': '1',
            
            # Grid (3D)
            'Grid/FromDepth': 'true',
            'Grid/CellSize': '0.05',
            'Grid/RangeMax': '8.0',
            'Grid/RayTracing': 'true',
            'Grid/3D': 'true',
            'Grid/GroundIsObstacle': 'false',
            'Grid/MaxObstacleHeight': '2.0',
            
            # Optimizer (0=TORO, 1=g2o, 2=GTSAM)
            'Optimizer/Strategy': '1',
            'Optimizer/Iterations': '100',
            'Optimizer/Robust': 'true',
        }],
        remappings=[
            ('rgb/image', '/camera/rgbd/image_raw'),
            ('depth/image', '/camera/rgbd/depth/image_raw'),
            ('rgb/camera_info', '/camera/rgbd/camera_info'),
            ('scan_cloud', '/scan_3d'),
            ('odom', '/odom')
        ],
        arguments=['--delete_db_on_start', '--ros-args', '--log-level', 'info']
    )
    
    # RTAB-Map Visualization
    rtabmap_viz = Node(
        package='rtabmap_viz',
        executable='rtabmap_viz',
        output='screen',
        parameters=[{
            'use_sim_time': use_sim_time,
            'subscribe_odom_info': True,
            'subscribe_scan_cloud': True,
            'frame_id': 'base_link',
            'odom_frame_id': 'odom',
            'wait_for_transform': 0.5,
            'approx_sync': True,
            'queue_size': 50,
            
            # Visualization settings
            'Grid/CellSize': '0.05',
            'Grid/RangeMax': '8.0',
            'Grid/3D': 'true',
            'Grid/FromDepth': 'true'
        }],
        remappings=[
            ('rgb/image', '/camera/rgbd/image_raw'),
            ('depth/image', '/camera/rgbd/depth/image_raw'),
            ('rgb/camera_info', '/camera/rgbd/camera_info'),
            ('scan_cloud', '/scan_3d'),
            ('odom', '/odom')
        ]
    )
    
    return LaunchDescription([
        declare_use_sim_time,
        rtabmap_slam,
        rtabmap_viz
    ])
