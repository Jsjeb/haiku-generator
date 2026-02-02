from ai import call_gpt

def main():
    # TODO: your code here
    name =input("Enter your name: ")
    topic=input("Enter a topic: ")
    print("Creating your haiku...")
    haiku= call_gpt(f"What is the haiku for {name} on {topic}? ")
    print(haiku)
    pass