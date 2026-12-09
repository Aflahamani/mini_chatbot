# ROS 2 Mini Chatbot 🤖

A simple terminal-based chatbot developed using **ROS 2 Humble and Python**. This project demonstrates basic ROS 2 communication using publishers, subscribers, and String messages.

The chatbot receives user messages through a ROS 2 topic, processes keywords, and publishes appropriate responses through another topic.

## 🚀 Features

- Terminal-based user interaction.
- ROS 2 Publisher and Subscriber communication.
- Keyword-based responses using Python `if-elif-else`.
- Random motivational messages using Python lists.
- Message counter to track user messages.
- Multi-threaded terminal input.

## 🛠️ Technologies Used

- Ubuntu 22.04 LTS
- ROS 2 Humble
- Python 3
- `rclpy`
- `std_msgs`
- Git and GitHub

## 📂 Project Structure

```text
mini_chatbot/
│
├── mini_chatbot/
│   ├── __init__.py
│   └── chatbot_node.py
│
├── package.xml
├── setup.py
├── setup.cfg
└── README.md
```

## 💬 Chatbot Responses

| User Input | Chatbot Response |
|---|---|
| hello | Hi! How are you? |
| bye | Goodbye! |
| help | Random encouragement message |
| Other text | Sorry, I don't understand. Type help! |

## 📡 ROS 2 Communication

The chatbot uses two ROS 2 topics:

| Topic | Message Type | Purpose |
|---|---|---|
| `/user_input` | `std_msgs/msg/String` | Receives user messages |
| `/chatbot_response` | `std_msgs/msg/String` | Publishes chatbot responses |

### Communication Flow

```text
       User (Terminal)
             |
             v
      Publisher Node
             |
             v
        /user_input
             |
             v
      Subscriber Callback
             |
             v
       Keyword Processing
             |
             v
      /chatbot_response
             |
             v
        Chatbot Reply
```

## ⚙️ Installation

### 1. Create a ROS 2 workspace

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
```

### 2. Clone the repository

```bash
git clone https://github.com/Aflahamani/mini_chatbot.git
```

### 3. Install dependencies

```bash
sudo apt update
sudo apt install ros-humble-rclpy ros-humble-std-msgs
```

### 4. Build the package

```bash
cd ~/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select mini_chatbot
```

### 5. Source the workspace

```bash
source ~/ros2_ws/install/setup.bash
```

## ▶️ Run the Chatbot

Execute the following command:

```bash
ros2 run mini_chatbot chatbot
```

## 🖥️ Sample Terminal Output

```text
Chatbot started! Type something.

You: hello

Chatbot: Hi! How are you?
Messages received: 1

You: help

Chatbot: Every expert was once a beginner!
Messages received: 2

You: bye

Chatbot: Goodbye!
Messages received: 3
```

## 🔍 Monitor ROS 2 Topics

To view available topics:

```bash
ros2 topic list
```

To monitor user messages:

```bash
ros2 topic echo /user_input
```

To monitor chatbot responses:

```bash
ros2 topic echo /chatbot_response
```

## 🎯 Skills Practiced

- ROS 2 Nodes
- Publishers and Subscribers
- ROS 2 Topics
- Python String Handling
- Conditional Statements
- Loops and Lists
- Random Module
- Threading
- Git and GitHub

## 🔮 Future Improvements

- Add more keyword-based responses.
- Maintain conversation history.
- Add a graphical user interface.
- Integrate an AI-based response system.

## 👨‍💻 Author

**Aflah Amani**

GitHub: [@Aflahamani](https://github.com/Aflahamani)

Project Repository: [mini_chatbot](https://github.com/Aflahamani/mini_chatbot)

---

⭐ If you find this project useful, consider giving it a star!
