from setuptools import find_packages, setup

package_name = 'topic_py_pkg'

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
    maintainer='xuan-514',
    maintainer_email='tenxuan0918@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "publisher_py_node = topic_py_pkg.publisher_py_node:main",
            "subscriber_py_node = topic_py_pkg.subscriber_py_node:main",
        ],
    },
)
