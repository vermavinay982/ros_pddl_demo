#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from plansys2_msgs.srv import GetPlan
from std_msgs.msg import String
import time

class PlannerDispatcher(Node):
    def __init__(self):
        super().__init__('planner_dispatcher')
        self.cli = self.create_client(GetPlan, '/planner/get_plan')
        self.pub = self.create_publisher(String, '/action_dispatch', 10)

        if not self.cli.wait_for_service(timeout_sec=5.0):
            self.get_logger().error("Planner service /planner/get_plan not available")
            raise RuntimeError("Planner service not available")

    def request_and_dispatch(self, domain_str=None, problem_str=None, sleep_between=2.0):
        # if you want to use files instead of inline strings, change these to read from disk
        if domain_str is None:
            domain_str = """(define (domain rooms)
  (:requirements :strips :typing)
  (:types room)
  (:predicates (robot_at ?r - room))
  (:action move
    :parameters (?from - room ?to - room)
    :precondition (robot_at ?from)
    :effect (and (not (robot_at ?from)) (robot_at ?to))))
"""
        if problem_str is None:
            problem_str = """(define (problem test_problem)
  (:domain rooms)
  (:objects room1 room2 - room)
  (:init (robot_at room1))
  (:goal (robot_at room2))
)
"""

        req = GetPlan.Request()
        req.domain = domain_str
        req.problem = problem_str
        self.get_logger().info("Calling planner...")
        fut = self.cli.call_async(req)
        rclpy.spin_until_future_complete(self, fut, timeout_sec=10.0)
        res = fut.result()
        if not res or not res.success:
            self.get_logger().error(f"Planner failed or returned empty: {res}")
            return False

        # res.plan.items is a list of PlanItem; each PlanItem has .action string like "(move room1 room2)"
        items = res.plan.items
        self.get_logger().info(f"Dispatching {len(items)} actions")
        for item in items:
            action_str = item.action.strip()
            # convert "(move a b)" -> "move a b"
            if action_str.startswith("(") and action_str.endswith(")"):
                action_str = action_str[1:-1].strip()
            msg = String()
            msg.data = action_str
            self.get_logger().info(f"Publishing action: '{msg.data}'")
            self.pub.publish(msg)
            # naive wait for executor to do thing; increase if your robot needs more time
            time.sleep(sleep_between)
        self.get_logger().info("All actions dispatched")
        return True

def main():
    rclpy.init()
    node = PlannerDispatcher()
    try:
        success = node.request_and_dispatch()
    except Exception as e:
        node.get_logger().error(f"Exception: {e}")
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
