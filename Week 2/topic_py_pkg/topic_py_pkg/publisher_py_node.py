import rclpy
from rclpy.node import Node
from std_msgs.msg import String


def main(args=None):
    rclpy.init(args=args)

    node = Node("publisher_py_node")
    publisher = node.create_publisher(String, "/my_topic", 10)

    message = String()
    message.data = "Hello world!"

    def timer_callback():
        node.get_logger().info(f'Publishing: "{message.data}"')
        publisher.publish(message)

    # 1.0 秒一次，对应 C++ 里的 rclcpp::Rate loop_rate(1)
    timer = node.create_timer(1.0, timer_callback)

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_timer(timer)
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
