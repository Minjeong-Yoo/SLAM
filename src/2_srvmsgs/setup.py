from setuptools import find_packages, setup

package_name = '2_srvmsgs'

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
            'srv_client = 2_srvmsgs.add_ints_client:main',
            'srv_server = 2_srvmsgs.add_ints_server:main',
        ],
    },
)
