"""
Structural Analysis Calculator
Simply supported beams under UDL
and concentrated point loads.
"""


# Support reactions under UDL
def udl_reactions(w, L):
    RA = w * L / 2
    RB = w * L / 2
    return RA, RB


# Support reactions under point load
def point_load_reactions(P, L, a):
    if L <= 0 or not 0 <= a <= L:
        raise ValueError("Invalid beam dimensions")

    b = L - a
    RA = P * b / L
    RB = P * a / L
    return RA, RB


# Shear force at distance x
def shear_at_x(w, L, x):
    if not 0 <= x <= L:
        raise ValueError("Invalid position")

    RA = w * L / 2
    return RA - w * x


# Bending moment at distance x
def moment_at_x(w, L, x):
    if not 0 <= x <= L:
        raise ValueError("Invalid position")

    RA = w * L / 2
    return RA * x - w * x ** 2 / 2


# Maximum bending moment under UDL
def maximum_moment(w, L):
    return w * L ** 2 / 8


# Maximum deflection under UDL
def maximum_deflection(w, L, E, I):
    if E <= 0 or I <= 0:
        raise ValueError("Invalid material properties")

    return 5 * w * L ** 4 / (384 * E * I)


if __name__ == "__main__":
    w = 10
    L = 6

    RA, RB = udl_reactions(w, L)

    print("STRUCTURAL ANALYSIS")
    print("Reaction A:", RA, "kN")
    print("Reaction B:", RB, "kN")
    print("Maximum BM:", maximum_moment(w, L), "kNm")

    print("\nDistance | Shear Force | Bending Moment")

    for x in range(7):
        V = shear_at_x(w, L, x)
        M = moment_at_x(w, L, x)

        print(f"{x:8} | {V:11.2f} | {M:14.2f}")
