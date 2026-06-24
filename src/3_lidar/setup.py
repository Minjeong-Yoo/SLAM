from setuptools import find_packages, setup

package_name = '3_lidar'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='user10',
    maintainer_email='myu6715@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'collsion_avoidance_node = 3_lidar.collision_avoidance:main',
            #'control_node = 3_lidar.control:main'
            # 'simple_obstacle_avoider = 3_lidar.simpleOa:main',
        ],
    },
)
