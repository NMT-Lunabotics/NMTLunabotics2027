from setuptools import find_packages, setup

package_name = 'livox_pointcloud_converter'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/config', ['config/livox_visualization.rviz']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='amaya',
    maintainer_email='amaya.olivas@student.nmt.edu',
    description='Converts Livox CustomMsg data into standard ROS2 PointCloud2 messages for visualization and processing.',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'livox_to_pointcloud = livox_pointcloud_converter.livox_to_pointcloud:main'
        ],
    },
)
