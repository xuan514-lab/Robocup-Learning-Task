import rclpy
from rclpy.node import Node
from std_msgs.msg import String


def main(args=None):
    rclpy.init(args=args)

    node = Node("subscriber_py_node")

    def callback(msg: String):
        node.get_logger().info(f"Receive : {msg.data}")

    node.create_subscription(String, "/my_topic", callback, 10)

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
