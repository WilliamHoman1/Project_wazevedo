""" Troubleshoot BMI Program"""


def body_mass_index(height, weight):
    """Calculates BMI based on height and weight."""
    return weight / height * height * 703


if __name__ == '__main__':
    h = float(input("Enter your height: "))
    w = float(input("Enter your weight: "))
    print("The BMI is", body_mass_index(h, w))
