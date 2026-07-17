import rclpy
from rclpy.node import Node

from sensor_msgs.msg import BatteryState, Imu

SAFE_VOLTAGE = 14.0


class BlueROV2Sensors(Node):
    def __init__(self):
        super().__init__("bluerov2_sensors")

        #attribtes updated by calbacks
        self.voltage = None
        self.angular_velocity = None
        self.linear_acceleration = None

        #batter subscrption
        self.battery_sub = self.create_subscription(
            BatteryState,
            "battery_state",
            self.battery_callback,
            10
        )

        #IMU subscrition
        self.imu_sub = self.create_subscription(
            Imu,
            "imu",
            self.imu_callback,
            10
        )

        self.get_logger().info("bluerov2_sensors node started")

    #batter warngin
    def battery_callback(self, msg):
        self.voltage = msg.voltage                     
        if self.voltage < SAFE_VOLTAGE:                
            self.get_logger().warn(
                f"Battery voltage low: {self.voltage} V"
            )
        elif self.voltage >= SAFE_VOLTAGE:
            self.get_logger().info(
                f"Battery voltage normal: {self.voltage} V"
            )

    def imu_callback(self, msg):
        self.angular_velocity = msg.angular_velocity
        self.linear_acceleration = msg.linear_acceleration


def main(args=None):
    rclpy.init(args=args)
    node = BlueROV2Sensors()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        print("\nKeyboardInterrupt received, shutting down...")
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()