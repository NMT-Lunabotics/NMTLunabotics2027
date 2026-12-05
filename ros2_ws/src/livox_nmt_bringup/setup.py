from setuptools import find_packages, setup

package_name = 'livox_nmt_bringup'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch',
            ['launch/msg_NMT_MID360s_launch.py']),
        ('share/' + package_name + '/config',
            ['config/NMT_MID360s_config.json']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='amaya',
    maintainer_email='amaya.olivas@student.nmt.edu',
    description='NMT-specific Livox Mid-360S configuration and launch files.',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        ],
    },
)
