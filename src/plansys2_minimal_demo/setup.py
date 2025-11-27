from setuptools import find_packages, setup

package_name = 'plansys2_minimal_demo'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/plansys2_minimal_demo/pddl', [
            'pddl/domain.pddl',
            'pddl/problem.pddl'
        ]),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='vinay',
    maintainer_email='vinay@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'test_planner = plansys2_minimal_demo.test_plansys2_client:main',
        ],
    },
)
