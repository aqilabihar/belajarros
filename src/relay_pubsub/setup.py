from setuptools import find_packages, setup

package_name = 'relay_pubsub'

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
    maintainer='suraqil',
    maintainer_email='suraqil@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'talker = relay_pubsub.talker:main',
            'relay = relay_pubsub.relay:main',
            'listener = relay_pubsub.listener:main',
        ],
    },
)
