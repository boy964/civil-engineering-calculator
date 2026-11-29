"""
Civil Engineering Calculator
Construction estimation and basic structural analysis.
All calculations use SI units.
"""


# 1. Concrete volume (m³)
def concrete_volume(length, width, depth):
    return length * width * depth


# 2. Steel weight (kg)
def steel_weight(diameter, length):
    return (diameter ** 2 / 162) * length


# 3. Beam self-weight (kN/m)
def beam_self_weight(width, depth, density=25):
    return width * depth * density


# 4. Maximum shear force (kN)
# Simply supported beam with full-span UDL
def shear_force(load, span):
    return load * span / 2


# 5. Maximum bending moment (kNm)
# Simply supported beam with full-span UDL
def bending_moment(load, span):
    return load * span ** 2 / 8


# 6. Approximate brick quantity
def brick_quantity(wall_volume):
    return round(wall_volume / 0.002)


# 7. Compressive stress (N/mm²)
def compressive_stress(force, area):
    if area <= 0:
        raise ValueError("Area must be positive")
    return force / area


# 8. Excavation volume (m³)
def excavation_volume(length, width, depth):
    return length * width * depth


if __name__ == "__main__":
    print("CIVIL ENGINEERING CALCULATOR")
    print("-" * 40)

    print("Concrete Volume:",
          concrete_volume(5, 3, 0.15), "m³")

    print("Steel Weight:",
          round(steel_weight(12, 10), 2), "kg")

    print("Beam Self Weight:",
          beam_self_weight(0.3, 0.5), "kN/m")

    print("Maximum Shear Force:",
          shear_force(10, 6), "kN")

    print("Maximum Bending Moment:",
          bending_moment(10, 6), "kNm")

    print("Brick Quantity:",
          brick_quantity(2), "bricks")

    print("Compressive Stress:",
          compressive_stress(20000, 1000), "N/mm²")

    print("Excavation Volume:",
          excavation_volume(5, 2, 1.5), "m³")
