#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);

    auto node = std::make_shared<rclcpp::Node>("publisher_cpp_node");

    auto publisher = node->create_publisher<std_msgs::msg::String>("/my_topic", 10);

    std_msgs::msg::String message;
    message.data = "Hello world!";

    rclcpp::Rate loop_rate(1);

    while (rclcpp::ok())
    {
        RCLCPP_INFO(node->get_logger(), "Publishing: '%s'", message.data.c_str());
        publisher->publish(message);
        loop_rate.sleep();
    }

    rclcpp::shutdown();
    return 0;
}