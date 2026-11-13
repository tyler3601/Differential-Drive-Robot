"""Node to control flip ddrive_bot"""

import sys

from example_interfaces.msg import Int64
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_srvs.srv import Empty
from sensor_msgs.msg import JointState
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry


class MyNode(Node):
    """
    Node that flips ddrive_bot

    Publishes
    ---------
    velocity_rob : geometry_msgs/msg/Twist Message- the velocity commanded to ddrive_robot

    Parameters
    ----------
    increment : Integer - the amount to increment the count by each time

    default_vel : Integer - the default forward velocity to move

    Subscribes
    ----------
    joint_states (sensor_msgs/msg/JointState) - joint states from Gazebo (bridge)

    odom (nav_msgs/msg/Odometry ) - odometry from Gazebo (bridge)

    """

    def __init__(self):
        """Create FlipNode."""
        super().__init__('FlipNode')
        self.get_logger().info('FlipNode')
        self.default_frwd_vel = self.declare_parameter('default_fwrd_vel', 19.0).value
        self.default_back_vel = self.declare_parameter('default_back_vel', 19.0).value
        self._pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self._tmr = self.create_timer(0.5, self.timer_callback)
        self._joint_sub = self.create_subscription(JointState, '/joint_states', self.joint_callback, 10)
        self._odom_ub = self.create_subscription(Odometry, '/odom', self.odom_callback, 10)
        self._count = 0

    def timer_callback(self):
        """Flip robot by moving forward and then back"""
        velocity_rob = Twist()

        # BEGIN_CITATION [6]
        if (self._count // 10) % 2 == 0:
        # END_CITATION
            velocity_rob.linear.x = self.default_frwd_vel
        else:
            velocity_rob.linear.x = -self.default_back_vel
            

        self._pub.publish(velocity_rob)
        self._count += 1

    def joint_callback(self,joint_msg):
        """Receive joint info"""
        self.joints = joint_msg

    def odom_callback(self, odom_msg):
        """Receive odom info"""
        self.odom = odom_msg
        q = odom_msg.pose.pose.orientation


def main(args=None):
    """Entrypoint for the FlipNode ROS node."""
    try:
        with rclpy.init(args=args):
            node = MyNode()
            rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == '__main__':
    main(sys.argv)