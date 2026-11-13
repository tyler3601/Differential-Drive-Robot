from setuptools import find_packages, setup
from pathlib import Path

def recursive_files(prefix, path):
    """
    Recurse over path returning a list of tuples suitable for use with setuptools data_files.
    :param prefix: prefix path to prepend to the path
    :param path: Path to directory to recurse. Path should not have a trailing '/'
    :return: List of tuples. First element of each tuple is destination path, second element is a list of files to copy to that path
    """
    return [(str(Path(prefix)/subdir),
             [str(file) for file in subdir.glob('*') if not file.is_dir()] ) for subdir in Path(path).glob('**') if subdir.is_dir()]


package_name = 'diff_drive'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/hook', ['env-hooks/ddrive.dsv']),
        ('share/' + package_name + '/config', [
            'config/physical.yaml',
            'config/ddrive_rviz.rviz',
        ]),
        ('share/' + package_name + '/urdf', [
            'urdf/ddrive.urdf.xacro',
            'urdf/ddrive.gazebo.xacro',
        ]),
        ('share/' + package_name + '/launch', [
            'launch/ddrive.launch.xml',
            'launch/ddrive_rviz.launch.xml',
            'launch/bridge.yaml',
        ]),
        *recursive_files('share/' + package_name, "models"),
        *recursive_files('share/' + package_name, "worlds"),
        *recursive_files('share/' + package_name, "launch")

    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='tylermoran',
    maintainer_email='tmoran360@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'flip = diff_drive.flip:main',
        ],
    },
)
