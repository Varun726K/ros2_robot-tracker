import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point


class PositionPublisher(Node):
    def __init__(self):
        super().__init__('position_publisher')
        self.publisher_ = self.create_publisher(Point, 'robot_position', 10)
        self.timer = self.create_timer(0.5, self.publish_position)
        self.x, self.y = 0.0, 0.0
        self.goal = (5.0, 5.0)
        self.speed = 0.2

    def publish_position(self):
        # Move toward goal
        dx = self.goal[0] - self.x
        dy = self.goal[1] - self.y
        distance = math.sqrt(dx**2 + dy**2)

        if distance > 0.1:
            self.x += self.speed * dx / distance
            self.y += self.speed * dy / distance
        else:
            self.get_logger().info("Goal reached!")
            return

        msg = Point()
        msg.x, msg.y = self.x, self.y
        self.publisher_.publish(msg)
        self.get_logger().info(f'Published position: ({msg.x:.2f}, {msg.y:.2f})')


def main(args=None):
    rclpy.init(args=args)
    node = PositionPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
