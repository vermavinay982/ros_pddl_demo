# PlanSys2 Minimal Demo (ROS 2 + Python Executor)

This workspace demonstrates a minimal end-to-end PlanSys2 pipeline:

1. Build a ROS 2 workspace with a custom Python package
2. Run the PlanSys2 core system
3. Provide a Python-based planner client
4. Dispatch actions to an executor node
5. Use your own domain/problem PDDL files

## Workspace Setup

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws

cd src
ros2 pkg create --build-type ament_python tb3_plansys2_demo \
  --dependencies rclpy geometry_msgs nav_msgs std_msgs tf_transformations rospy

cd ..
colcon build
source install/setup.bash
```

## Python Action Executor

Create:
`~/ros2_ws/src/tb3_plansys2_demo/tb3_action_executor.py`

Then rebuild:

```bash
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash
```

## Running PlanSys2 Core

```bash
ros2 launch plansys2_bringup plansys2_bringup_launch_monolithic.py \
  model_file:="$HOME/ros2_ws/src/plansys2_minimal_demo/pddl/domain.pddl" \
  problem_file:="$HOME/ros2_ws/src/plansys2_minimal_demo/pddl/problem.pddl"
```

## Testing the Planner

```bash
source ~/ros2_ws/install/setup.bash
ros2 run plansys2_minimal_demo test_planner
```

## Running With Custom PDDL Files

```bash
ros2 run plansys2_minimal_demo test_planner \
  --domain-file "$HOME/ros2_ws/src/plansys2_minimal_demo/pddl/domain3.pddl" \
  --problem-file "$HOME/ros2_ws/src/plansys2_minimal_demo/pddl/problem3.pddl"
```

## Planner Client Options

Two versions exist:

### Minimal Inline Client

- Uses inline PDDL strings
- Publishes actions on `/action_dispatch`

### Full File-Based Client

- Reads domain/problem from CLI args, ROS params, or defaults
- Dispatches plan items one by one

Run:

```bash
ros2 run plansys2_minimal_demo test_plansys2_client \
  --domain-file ~/ros2_ws/src/plansys2_minimal_demo/pddl/domain3.pddl \
  --problem-file ~/ros2_ws/src/plansys2_minimal_demo/pddl/problem3.pddl
```

## Typical Demo Flow

### Terminal 1 — PlanSys2 Core

```bash
ros2 launch plansys2_bringup plansys2_bringup_launch_monolithic.py \
  model_file:=~/ros2_ws/src/plansys2_minimal_demo/pddl/domain3.pddl \
  problem_file:=~/ros2_ws/src/plansys2_minimal_demo/pddl/problem3.pddl
```

### Terminal 2 — Action Executor

```bash
ros2 run tb3_plansys2_demo tb3_action_executor
```

### Terminal 3 — Planner Client

```bash
ros2 run plansys2_minimal_demo test_plansys2_client \
  --domain-file ~/ros2_ws/src/plansys2_minimal_demo/pddl/domain3.pddl \
  --problem-file ~/ros2_ws/src/plansys2_minimal_demo/pddl/problem3.pddl
```

## Extend This Demo

You can now extend this project with:
- Additional PDDL actions
- Robot control inside executor
- Nav2 + SLAM integration
- Behavior Trees
