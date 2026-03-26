class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.traveled_distance = 0

    def accelerate(self, change):
        self.current_speed += change

        if self.current_speed > self.max_speed:
            self.current_speed = self.max_speed

        if self.current_speed < 0:
            self.current_speed = 0


if __name__ == "__main__":
    car = Car("ABC-123", 142)

    car.accelerate(30)
    car.accelerate(70)
    car.accelerate(50)

    print("Speed:", car.current_speed)

    car.accelerate(-200)
    print("After brake:", car.current_speed)