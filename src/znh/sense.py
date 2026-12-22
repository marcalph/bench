import zenoh
import random
import time

random.seed(42)


def get_value():
    return random.randint(1, 100)


if __name__ == "__main__":
    with zenoh.open(zenoh.Config()) as session:
        key = "world/robot/age"
        pub = session.declare_publisher(key)
        while True:
            t = get_value()
            buf = f"{t}"
            print(f"putting data ('{key}'): '{buf}'")
            pub.put(buf)
            time.sleep(1)
