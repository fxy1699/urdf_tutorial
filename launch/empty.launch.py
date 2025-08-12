from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    # 找到ros_gz_sim包的路径
    ros_gz_sim_share = FindPackageShare(package='ros_gz_sim').find('ros_gz_sim')
    
    # 包含官方的gz_sim.launch.py
    gz_sim_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [ros_gz_sim_share, '/launch/gz_sim.launch.py']
        ),
        launch_arguments={
            'gz_args': 'empty.sdf',  # 指定世界文件
            'headless': 'false'      # false表示显示图形界面
        }.items()
    )
    
    return LaunchDescription([gz_sim_launch])