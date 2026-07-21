import os
import math

from ament_index_python import get_package_share_directory

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node



def generate_launch_description():

    # Define parameters
    robot_names = ["rosbot1", "rosbot3", "rosbot4", "rosbot5"]
    # robot_names = ["rosbot1"]
    field_min = [-1.6, -1.0] # [x_min, y_min]
    field_max = [ 1.6,  1.0] # [x_max, y_max]

    # Generate file to turtlebot model
    turtlebot_file = os.path.join(
        get_package_share_directory("waypoint_control"),
        "config/tb3_burger.sdf"
    )

    # Init list of launch entries
    launch_entries = []

    # Launch gazebo server (backend)
    launch_entries.append(IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(
            get_package_share_directory("gazebo_ros"), 
            "launch/gzserver.launch.py")),
        launch_arguments=[
            ("world", os.path.join(get_package_share_directory("turtlebot3_gazebo"), "worlds/empty_world.world"))
        ]
    ))

    # Launch gazebo client GUI (frontend)
    launch_entries.append(IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(
            get_package_share_directory("gazebo_ros"),
            "launch/gzclient.launch.py"))
    ))

    # Calculate spawn geometry for robots
    field_middle =    [0.5 * (field_max[0]+field_min[0]), 
                       0.5 * (field_max[1]+field_min[0])]
    field_radius = min(0.5 * (field_max[0]-field_min[0]),
                       0.5 * (field_max[1]-field_min[1]))
    field_radius *= 0.7 # Safety factor

    # Iterate through robots
    for i in range(len(robot_names)):
        robot_name = robot_names[i]
        robot_angle = 2*math.pi/len(robot_names) * i
        robot_x = field_middle[0] + field_radius * math.cos(robot_angle)
        robot_y = field_middle[1] + field_radius * math.sin(robot_angle)
        robot_Y = robot_angle
        # Create spawn node
        launch_entries.append(Node(
            package="gazebo_ros",
            executable="spawn_entity.py",
            # output="screen",
            arguments=[
                "-entity", robot_name,
                "-file", turtlebot_file,
                "-x", "%.4f" % robot_x,
                "-y", "%.4f" % robot_y,
                "-z", "0.01",
                "-Y", "%.4f" % robot_Y,
                "-robot_namespace", robot_name
            ]
        ))
        # Create odom-to-pose node
        launch_entries.append(Node(
            package="waypoint_control",
            executable="gazebo_odom_to_pose",
            namespace=robot_name,
            # output="screen",
        )) 
    
    return LaunchDescription(launch_entries)