class Patient:
    def __init__(self, name, height, weight):
        self.__name = name
        self.__height = height
        self.__weight = weight

    @property
    def bmi(self):
        return self.__weight / self.__height ** 2
    
    @property
    def bmi_type(self):
        if self.bmi < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi < 25:
            return "Healthy"
        elif 25 <= self.bmi < 30:
            return "Overweight"
        else:
            return "Obese"

    def __str__(self):
        return f"Name: {self.__name:<30} Height: {f"{self.__height}m":<5} Weight: {f"{self.__weight}kg":<4} BMI: {self.bmi:.2f} ({self.bmi_type})"

def get_info():
    name = input("Enter Name (type 'exit' to stop): ")
    if name == "exit":
        return [name]
    height = int(input("Enter Height (cm): ")) * 0.01
    weight = int(input("Enter Weight (kg): "))
    return [name, height, weight]

patient_list = []

info = get_info()
while info[0] != "exit":
    patient_list.append(Patient(*info))
    info = get_info()

for patient in patient_list:
    print(patient)