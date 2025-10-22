import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point


class GoalMonitor(Node):
    def __init__(self):
        super().__init__('goal_monitor')
        self.subscription = self.create_subscription(
            Point,
            'robot_position',
            self.listener_callback,
            10)
        self.goal = (5.0, 5.0)

    def listener_callback(self, msg: Point):
        distance = math.sqrt((msg.x - self.goal[0])**2 + (msg.y - self.goal[1])**2)
        if distance < 0.2:
            self.get_logger().info(f'Robot reached the goal! ({msg.x:.2f}, {msg.y:.2f}) ✅')
        else:
            self.get_logger().info(f'Distance to goal: {distance:.2f}')


def main(args=None):
    rclpy.init(args=args)
    node = GoalMonitor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
