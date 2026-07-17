from setuptools import find_packages, setup

package_name = 'tutorial_ardusub'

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
    maintainer='canon',
    maintainer_email='canonknightils@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'bluerov2_sensors = tutorial_ardusub.bluerov2_sensors:main',

            'beyblade_node = tutorial_ardusub.beyblade:main'
        ],
    },
)