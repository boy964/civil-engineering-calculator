import unittest

from calculator import (
    concrete_volume,
    steel_weight,
    beam_self_weight,
    shear_force,
    bending_moment,
    brick_quantity,
    compressive_stress,
    excavation_volume
)

from structural_analysis import (
    udl_reactions,
    point_load_reactions,
    shear_at_x,
    moment_at_x,
    maximum_moment,
    maximum_deflection
)


class TestCivilCalculator(unittest.TestCase):

    def test_concrete_volume(self):
        self.assertAlmostEqual(
            concrete_volume(5, 3, 0.15), 2.25
        )

    def test_steel_weight(self):
        self.assertAlmostEqual(
            steel_weight(12, 10), 8.89, places=2
        )

    def test_beam_self_weight(self):
        self.assertAlmostEqual(
            beam_self_weight(0.3, 0.5), 3.75
        )

    def test_shear_force(self):
        self.assertEqual(shear_force(10, 6), 30)

    def test_bending_moment(self):
        self.assertEqual(bending_moment(10, 6), 45)

    def test_brick_quantity(self):
        self.assertEqual(brick_quantity(2), 1000)

    def test_compressive_stress(self):
        self.assertEqual(
            compressive_stress(20000, 1000), 20
        )

        with self.assertRaises(ValueError):
            compressive_stress(20000, 0)

    def test_excavation_volume(self):
        self.assertEqual(
            excavation_volume(5, 2, 1.5), 15
        )


class TestStructuralAnalysis(unittest.TestCase):

    def test_udl_reactions(self):
        self.assertEqual(
            udl_reactions(10, 6), (30, 30)
        )

    def test_point_load_reactions(self):
        self.assertEqual(
            point_load_reactions(30, 6, 2),
            (20, 10)
        )

        with self.assertRaises(ValueError):
            point_load_reactions(30, 0, 2)

    def test_shear_at_x(self):
        self.assertEqual(shear_at_x(10, 6, 0), 30)
        self.assertEqual(shear_at_x(10, 6, 3), 0)
        self.assertEqual(shear_at_x(10, 6, 6), -30)

    def test_moment_at_x(self):
        self.assertEqual(moment_at_x(10, 6, 0), 0)
        self.assertEqual(moment_at_x(10, 6, 3), 45)
        self.assertEqual(moment_at_x(10, 6, 6), 0)

    def test_maximum_moment(self):
        self.assertEqual(maximum_moment(10, 6), 45)

    def test_maximum_deflection(self):
        self.assertAlmostEqual(
            maximum_deflection(
                10000, 6, 200e9, 0.0001
            ),
            0.0084375
        )

        with self.assertRaises(ValueError):
            maximum_deflection(10000, 6, 0, 0.0001)


if __name__ == "__main__":
    unittest.main()
