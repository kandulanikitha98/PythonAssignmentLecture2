class Car:
    def __init__(self, v1, v2):
        self.registration_number = v1
        self.maximum_speed = v2
        self.current_speed = 0
        self.travelled_distance = 0
    def accelerate(self, change_of_speed):
        self.current_speed += change_of_speed
        if self.current_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed
        if self.current_speed < 0:
            self.current_speed = 0
    def drive(self, hours):#drive method,hours parameter
        self.travelled_distance += self.current_speed * hours
car1 = Car("ABC-123", 142)
car1.current_speed = 60
print("current_speed:", car1.current_speed)
car1.travelled_distance = 2000
car1.drive(1.5)
print("Travelled_distance:", car1.travelled_distance)