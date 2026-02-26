import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Talker(Node):
    def __init__(self):
        super().__init__('talker')
        self.declare_parameter('rate_hz',2.0)
        self.declare_parameter('prefix','msg')

        self.pub = self.create_publisher(String, '/in',10)
        self.count = 0

        rate = float(self.get_parameter('rate_hz').value)
        period = 1.0/ max(rate,0.1)
        self.timer = self.create_timer(period, self.on_timer)
        
        self.get_logger().info('talker publish to /in')

    def on_timer(self):
        prefix = str(self.get_parameter('prefix').value)
        msg = String()
        msg.data = f'{prefix} #{self.count}'
        self.pub.publish(msg)
        self.get_logger().info(f'PUB /in {msg.data}')
        self.count += 1

def main():
    rclpy.init()
    node = Talker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()