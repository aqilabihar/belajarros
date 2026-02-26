#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Relay(Node):
    def __init__(self):
        super().__init__('relay')
        self.declare_parameter('tag', '[relay]')

        self.sub = self.create_subscription(String, '/in', self.on_msg, 10)
        self.pub = self.create_publisher(String, '/out', 10)

        self.get_logger().info('Relay: /in -> /out')

    def on_msg(self, msg: String):
        tag = str(self.get_parameter('tag').value)
        out = String()
        out.data = f'{tag} {msg.data}'
        self.pub.publish(out)
        self.get_logger().info(f'SUB /in: {msg.data} | PUB /out: {out.data}')

def main():
    rclpy.init()
    node = Relay()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
