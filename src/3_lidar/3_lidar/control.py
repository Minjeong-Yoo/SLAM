import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool
from geometry_msgs.msg import TwistStamped

class Control(Node):
    def __init__(self):
        super().__init__('control_node')
        self.sub_ = self.create_subscription(Bool, '/obstacle', self.callback, 10)
        self.pub_ = self.create_publisher(TwistStamped, '/cmd_vel', 10)

    def callback(self, msg_):
        msg = TwistStamped()
        if msg_.data == True:
            msg.twist.angular.z = 1.0
            msg.twist.linear.x = 0.0   
        else:
            msg.twist.linear.x = 0.1
            msg.twist.angular.z = 0.0
        self.pub_.publish(msg)


def main():
    rclpy.init()
    node = Control()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()