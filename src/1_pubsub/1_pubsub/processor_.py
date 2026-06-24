import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32MultiArray, String

class Processor(Node):
    def __init__(self):
        super().__init('proc')
        self.subscription_ = self.create_subscription(String, '/direction', self.callback, 10)
        self.pub_ = self.create_publisher(Int32MultiArray, '/pos', 10)
        self.x = 0.0
        self.y = 0.0

    def callback(self, direction):
        if direction == 'w':
            self.y += 1.0
        elif direction == 'a':
            self.x -= 1.0
        elif direction == 's':
            self.y -= 1.0
        elif direction == 'd':
            self.x += 1.0

        msg = Int32MultiArray()
        msg.data[0] = self.x
        msg.data[1] = self.y
        self.pub_.publish(msg)
        self.get_logger().info(f'Published: {self.x}, {self.y}')

def main():
    rclpy.init()
    node = Processor()
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
        