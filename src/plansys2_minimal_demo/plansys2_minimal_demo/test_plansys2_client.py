import os
from pathlib import Path
import rclpy
from rclpy.node import Node
from plansys2_msgs.srv import GetPlan
from std_msgs.msg import String
import time

class PlannerDispatcher(Node):
    def __init__(self):
        super().__init__('planner_dispatcher')
        # declare optional parameters so you can pass them from launch
        self.declare_parameter('model_file', '')
        self.declare_parameter('problem_file', '')

        self.cli = self.create_client(GetPlan, '/planner/get_plan')
        self.pub = self.create_publisher(String, '/action_dispatch', 10)

        if not self.cli.wait_for_service(timeout_sec=5.0):
            self.get_logger().error("Planner service /planner/get_plan not available")
            raise RuntimeError("Planner service not available")

    def _read_file_content(self, path):
        if not path:
            return ''
        p = Path(path).expanduser()
        if not p.is_file():
            self.get_logger().warn(f"File not found: {p}")
            return ''
        try:
            return p.read_text()
        except Exception as e:
            self.get_logger().error(f"Failed to read {p}: {e}")
            return ''

    def request_and_dispatch(self, domain_str=None, problem_str=None, sleep_between=2.0):
        # Priority chain: explicit args -> node params -> env vars -> default paths
        if domain_str is None:
            # 1) try node parameter
            domain_file = self.get_parameter('model_file').get_parameter_value().string_value
            # 2) try env
            if not domain_file:
                domain_file = os.getenv('MODEL_FILE', '')
            # 3) fallback default path
            if not domain_file:
                domain_file = str(Path.home() / 'ros2_ws' / 'src' / 'plansys2_minimal_demo' / 'pddl' / 'domain.pddl')
            domain_str = self._read_file_content(domain_file)

        if problem_str is None:
            problem_file = self.get_parameter('problem_file').get_parameter_value().string_value
            if not problem_file:
                problem_file = os.getenv('PROBLEM_FILE', '')
            if not problem_file:
                problem_file = str(Path.home() / 'ros2_ws' / 'src' / 'plansys2_minimal_demo' / 'pddl' / 'problem.pddl')
            problem_str = self._read_file_content(problem_file)

        if not domain_str or not problem_str:
            self.get_logger().error("Domain or problem content empty — ensure files exist or pass strings/params")
            return False

        # prepare request and call planner
        req = GetPlan.Request()
        req.domain = domain_str
        req.problem = problem_str

        self.get_logger().info("Calling planner with domain/problem read from files...")
        fut = self.cli.call_async(req)
        rclpy.spin_until_future_complete(self, fut, timeout_sec=10.0)
        res = fut.result()
        if not res or not res.success:
            self.get_logger().error(f"Planner failed or returned empty: {res}")
            return False

        # dispatch actions (PlanItem.action strings typically like "(move room1 room2)")
        items = res.plan.items
        self.get_logger().info(f"Dispatching {len(items)} actions")
        for item in items:
            action_str = item.action.strip()
            if action_str.startswith("(") and action_str.endswith(")"):
                action_str = action_str[1:-1].strip()
            msg = String()
            msg.data = action_str
            self.get_logger().info(f"Publishing action: '{msg.data}'")
            self.pub.publish(msg)
            time.sleep(sleep_between)

        self.get_logger().info("All actions dispatched")
        return True

def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--domain-file", "-d", help="Path to domain PDDL file", default="")
    parser.add_argument("--problem-file", "-p", help="Path to problem PDDL file", default="")
    parser.add_argument("--sleep-between", "-s", type=float, help="Seconds between dispatched actions", default=2.0)
    args = parser.parse_args()

    # If CLI args provided, set env vars (node will pick these up)
    if args.domain_file:
        os.environ['MODEL_FILE'] = args.domain_file
    if args.problem_file:
        os.environ['PROBLEM_FILE'] = args.problem_file

    rclpy.init()
    node = PlannerDispatcher()
    try:
        success = node.request_and_dispatch(sleep_between=args.sleep_between)
    except Exception as e:
        node.get_logger().error(f"Exception: {e}")
    finally:
        node.destroy_node()
        rclpy.shutdown()

# def main():
#     rclpy.init()
#     node = PlannerDispatcher()
#     try:
#         success = node.request_and_dispatch()
#     except Exception as e:
#         node.get_logger().error(f"Exception: {e}")
#     finally:
#         node.destroy_node()
#         rclpy.shutdown()

if __name__ == '__main__':
    main()
