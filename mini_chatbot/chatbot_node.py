import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import random
import threading


class ChatbotNode(Node):

    def __init__(self):
        super().__init__('chatbot_node')

        # Publisher: sends user messages to /user_input
        self.user_publisher = self.create_publisher(
            String, '/user_input', 10
        )

        # Subscriber: receives messages from /user_input
        self.user_subscriber = self.create_subscription(
            String,
            '/user_input',
            self.respond_to_user,
            10
        )

        # Publisher: sends chatbot replies to /chatbot_response
        self.response_publisher = self.create_publisher(
            String, '/chatbot_response', 10
        )

        # Message counter
        self.message_count = 0

        # Encouragement messages
        self.encouragements = [
            "You can do it!",
            "Keep learning. You're doing great!",
            "Every expert was once a beginner!",
            "Never give up!"
        ]

        self.get_logger().info("Chatbot started! Type something.")

        # Run terminal input in a separate thread
        self.input_thread = threading.Thread(
            target=self.get_user_input,
            daemon=True
        )
        self.input_thread.start()

    def get_user_input(self):

        while rclpy.ok():

            try:
                text = input("You: ")

                msg = String()
                msg.data = text

                self.user_publisher.publish(msg)

                if text.lower().strip() == "bye":
                    break

            except EOFError:
                break

    def respond_to_user(self, msg):

        self.message_count += 1

        user_text = msg.data.lower().strip()

        if "hello" in user_text:
            response = "Hi! How are you?"

        elif "bye" in user_text:
            response = "Goodbye!"

        elif "help" in user_text:
            response = random.choice(self.encouragements)

        else:
            response = "Sorry, I don't understand. Type help!"

        # Publish chatbot response
        response_msg = String()
        response_msg.data = response

        self.response_publisher.publish(response_msg)

        print("\nChatbot:", response)
        print("Messages received:", self.message_count, "\n")


def main(args=None):

    rclpy.init(args=args)

    chatbot = ChatbotNode()

    try:
        rclpy.spin(chatbot)

    except KeyboardInterrupt:
        pass

    finally:
        chatbot.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
