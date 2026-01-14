class Patient:
    def __init__(self, name, height, weight):
        self.__name = name
        self.__height = height
        self.__weight = weight

    def __str__(self):
        return f"Name: {self.__name:<30} Height: {self.__height:<5} Weight: {self.__weight}"

def get_info():
    name = input("Enter Name (type 'exit' to stop): ")
    if name == "exit":
        return [name]
    height = input("Enter Height: ")
    weight = input("Enter Weight: ")
    return [name, height, weight]

patient_list = []

info = get_info()
while info[0] != "exit":
    patient_list.append(Patient(*info))
    info = get_info()

for patient in patient_list:
    print(patient)