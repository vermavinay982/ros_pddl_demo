# create workspace
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws

# create a python package for executor + helpers
cd src
ros2 pkg create --build-type ament_python tb3_plansys2_demo --dependencies rclpy geometry_msgs nav_msgs std_msgs tf_transformations rospy
# (we add rclpy & other deps)
cd ..
colcon build
source install/setup.bash




Action Executor (Python) — listens for dispatched actions and issues robot motion

Create file ~/ros2_ws/src/tb3_plansys2_demo/tb3_action_executor.py with this content:

# Rebuild and source
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash


# Start PlanSys2 core services
ros2 launch plansys2_bringup plansys2_bringup_launch_monolithic.py   model_file:="$HOME/ros2_ws/src/plansys2_minimal_demo/pddl/domain.pddl"   problem_file:="$HOME/ros2_ws/src/plansys2_minimal_demo/pddl/problem.pddl"

# Test your minimal client
source ~/ros2_ws/install/setup.bash
ros2 run plansys2_minimal_demo test_planner



######################################

# core service
ros2 launch plansys2_bringup plansys2_bringup_launch_monolithic.py   model_file:="$HOME/ros2_ws/src/plansys2_minimal_demo/pddl/domain.pddl" 

# run planner
ros2 run plansys2_minimal_demo test_planner --domain-file "$HOME/ros2_ws/src/plansys2_minimal_demo/pddl/domain3.pddl"  --problem-file "$HOME/ros2_ws/src/plansys2_minimal_demo/pddl/problem3.pddl"