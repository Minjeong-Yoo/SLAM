from setuptools import find_packages, setup

package_name = '1_pubsub'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', 
            ['launch/pubsub.launch.py']),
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
            # 'talker = 1_pubsub.talker:main',
            # 'listener = 1_pubsub.listener:main',
            'get_dir = 1_pubsub.publisher:main',
            'cal_loc =  1_pubsub.processor:main',
            'my_loc = 1_pubsub.subscriber:main',
        ]
    },
)
