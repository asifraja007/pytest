def calculate_speed(distance, time):
    return distance / time


def check_fuel(fuel):
    return "Fuel Sufficient" if fuel >= 20 else "Low Fuel"


def check_braking(distance):
    return "Brake" if distance <= 10 else "Continue"


def detect_obstacle(distance):
    return "Obstacle Detected" if distance <= 10 else "Road Clear"

def test_speed():
    print("Testing speed")
    assert calculate_speed(100, 2) == 50

def test_speed():
    assert calculate_speed(100, 2) == 50


def test_fuel():
    assert check_fuel(80) == "Fuel Sufficient"
    assert check_fuel(10) == "Low Fuel"


def test_braking():
    assert check_braking(5) == "Brake"
    assert check_braking(50) == "Continue"


def test_obstacle():
    assert detect_obstacle(3) == "Obstacle Detected"
    assert detect_obstacle(20) == "Road Clear"