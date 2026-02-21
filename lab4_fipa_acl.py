class Agent:

    def __init__(self, name):
        self.name = name

    def send_message(self, receiver, performative, content):
        message = {
            "performative": performative,
            "sender": self.name,
            "receiver": receiver.name,
            "content": content
        }
        print(f"\nMessage Sent: {message}")
        receiver.receive_message(message)

    def receive_message(self, message):
        print(f"{self.name} received message: {message}")
        self.parse_message(message)

    def parse_message(self, message):
        if message["performative"] == "INFORM":
            print(f"{self.name}: Information received - {message['content']}")
        elif message["performative"] == "REQUEST":
            print(f"{self.name}: Action requested - {message['content']}")
            self.take_action(message["content"])

    def take_action(self, content):
        print(f"{self.name} is responding to: {content}")


# Create agents
EDA = Agent("Emergency Detection Agent")
SRA = Agent("Security Response Agent")
MRA = Agent("Medical Response Agent")


# Simulate communication
EDA.send_message(SRA, "INFORM", "Fire detected at Commonwealth Hall")
EDA.send_message(SRA, "REQUEST", "Dispatch fire response team immediately")

EDA.send_message(MRA, "INFORM", "Student collapsed in Lecture Hall 3")
EDA.send_message(MRA, "REQUEST", "Send medical team to Lecture Hall 3")