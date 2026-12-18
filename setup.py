from setuptools import find_packages, setup

setup(
    name='jolygmx',
    packages=find_packages(),
    # package_dir = {'':'jolib'},
    version='0.0.1',
    description='Library to assist the analysis of GROMACS SWAXS output',
    author='Johannes Allwang',
    include_package_data=True,
    license='MIT',
    package_dir={ "": "src" },
)
