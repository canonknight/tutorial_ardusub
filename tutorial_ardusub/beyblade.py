import rclpy
from std_srvs.srv import SetBool
from rclpy.node import Node
from mavros_msgs.msg import ManualControl

class beyBlade(Node):
    def __init__(self):
        super().__init__("beyblade_node")#names node
        
        self.arm_client = self.create_client(
            SetBool,    # the service type (imported)
            "/arming",  # the service name
        )

        request = SetBool.Request()
        request.data = True # set the request data to True(true arms the drone. flse disarms it)

        self.arm_client.wait_for_service(timeout_sec=5.0) # waits 5 seconds for the service to be available

        future = self.arm_client.call_async(request)

        self.pub = self.create_publisher(
            ManualControl,        # the message type (imported)
            "/manual_control",    # the topic the interface subscribes to
            10              # QOS (will be covered later)
            )
        
        self.start_time = self.get_clock().now()

        self.timer = self.create_timer(0.05, self.publish_ManualControl) # 20Hz timer, calls publish_ManualControl every second


    def forward_at(self, elapsed):
        forThrustCon = 50.0
        if(5 > elapsed):
            forward_thrust = 70.0

        if(5 <= elapsed < 20):
            forward_thrust = elapsed * forThrustCon
        
        if(20 <= elapsed < 30):
            forward_thrust = elapsed * (forThrustCon * -1.0)
    
        if(elapsed>=30):
            forward_thrust = -10.0
        
        return forward_thrust
    
    def rotate_at(self, elapsed):
        rotateCon = 37.0


        if(5 <= elapsed < 20):
            rotateVal = rotateCon

        if(20 <= elapsed < 30):
            rotateVal = -rotateCon

        if(elapsed >= 30 or elapsed < 5):
            rotateVal = -5.0
        
        return rotateVal
      

    def publish_ManualControl(self):

        elapsed = (self.get_clock().now() - self.start_time).nanoseconds / 1e9
          
        msg = ManualControl()
        msg.x = self.forward_at(elapsed)
        msg.y = 0.0
        msg.z = -7.0
        msg.r = self.rotate_at(elapsed)
        msg.buttons = 0

        self.get_logger().info(f"x thrust: {msg.x}")
        self.get_logger().info(f"r thrust: {msg.r}")

        self.pub.publish(msg)



def main(args=None):
    rclpy.init(args=args)
    node = beyBlade()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        print("\nKeyboardInterrupt received, shutting down...")
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()