import rclpy
from rclpy.node import Node


def main(args=None):
    rclpy.init(args=args)

    node = Node("my_py_node")
    node.get_logger().info("Hello World!")

    try:
        while rclpy.ok():
            rclpy.spin_once(node, timeout_sec=0.1)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
