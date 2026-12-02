class car:
    def __init__(self, v1, v2):
        self.registration_number = v1
        self.maximum_speed=v2
        self.current_speed=0
        self.travelled_distance=0
car1 = car("ABC-123",142) #car1 is a new object
print("Registration number:", car1.registration_number)
print("Maximum speed:", car1.maximum_speed)
print("Current speed:", car1.current_speed)
print("Travelled distance:", car1.travelled_distance)








