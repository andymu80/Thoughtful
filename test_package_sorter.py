"""
Comprehensive test suite for the package sorting module.

Tests cover:
- Standard packages
- Bulky packages (by volume and dimension)
- Heavy packages
- Rejected packages (both bulky and heavy)
- Edge cases and boundary conditions
- Invalid inputs
"""

import unittest
from package_sorter import sort


class TestPackageSorter(unittest.TestCase):
    """Test cases for the sort function."""
    
    # STANDARD Package Tests
    def test_standard_package_small(self):
        """Test a small standard package."""
        self.assertEqual(sort(10, 10, 10, 5), "STANDARD")
    
    def test_standard_package_medium(self):
        """Test a medium-sized standard package."""
        self.assertEqual(sort(50, 50, 50, 10), "STANDARD")
    
    def test_standard_package_large_but_not_bulky(self):
        """Test a large package that's still under bulky thresholds."""
        self.assertEqual(sort(99, 99, 99, 19), "STANDARD")
    
    # BULKY Package Tests (by volume)
    def test_bulky_by_volume_exact(self):
        """Test package with volume exactly 1,000,000 cm³."""
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")
    
    def test_bulky_by_volume_over(self):
        """Test package with volume over 1,000,000 cm³."""
        self.assertEqual(sort(100, 100, 101, 10), "SPECIAL")
    
    def test_bulky_by_volume_large(self):
        """Test package with significantly large volume."""
        self.assertEqual(sort(200, 200, 200, 10), "SPECIAL")
    
    # BULKY Package Tests (by dimension)
    def test_bulky_by_width_exact(self):
        """Test package with width exactly 150 cm."""
        self.assertEqual(sort(150, 50, 50, 10), "SPECIAL")
    
    def test_bulky_by_width_over(self):
        """Test package with width over 150 cm."""
        self.assertEqual(sort(200, 50, 50, 10), "SPECIAL")
    
    def test_bulky_by_height_exact(self):
        """Test package with height exactly 150 cm."""
        self.assertEqual(sort(50, 150, 50, 10), "SPECIAL")
    
    def test_bulky_by_height_over(self):
        """Test package with height over 150 cm."""
        self.assertEqual(sort(50, 200, 50, 10), "SPECIAL")
    
    def test_bulky_by_length_exact(self):
        """Test package with length exactly 150 cm."""
        self.assertEqual(sort(50, 50, 150, 10), "SPECIAL")
    
    def test_bulky_by_length_over(self):
        """Test package with length over 150 cm."""
        self.assertEqual(sort(50, 50, 200, 10), "SPECIAL")
    
    def test_bulky_multiple_dimensions(self):
        """Test package bulky in multiple dimensions."""
        self.assertEqual(sort(150, 150, 50, 10), "SPECIAL")
    
    # HEAVY Package Tests
    def test_heavy_exact(self):
        """Test package with mass exactly 20 kg."""
        self.assertEqual(sort(50, 50, 50, 20), "SPECIAL")
    
    def test_heavy_over(self):
        """Test package with mass over 20 kg."""
        self.assertEqual(sort(50, 50, 50, 25), "SPECIAL")
    
    def test_heavy_very_heavy(self):
        """Test a very heavy package."""
        self.assertEqual(sort(10, 10, 10, 100), "SPECIAL")
    
    # REJECTED Package Tests (both bulky and heavy)
    def test_rejected_bulky_by_volume_and_heavy(self):
        """Test package that's both bulky (by volume) and heavy."""
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")
    
    def test_rejected_bulky_by_dimension_and_heavy(self):
        """Test package that's both bulky (by dimension) and heavy."""
        self.assertEqual(sort(150, 50, 50, 20), "REJECTED")
    
    def test_rejected_very_large_and_heavy(self):
        """Test a very large and heavy package."""
        self.assertEqual(sort(200, 200, 200, 50), "REJECTED")
    
    def test_rejected_all_thresholds(self):
        """Test package that exceeds all thresholds."""
        self.assertEqual(sort(200, 150, 100, 25), "REJECTED")
    
    # Edge Cases: Boundary Values
    def test_boundary_just_under_bulky_volume(self):
        """Test volume just under 1,000,000 cm³."""
        # 99.9 * 100 * 100 = 999,000
        self.assertEqual(sort(99.9, 100, 100, 10), "STANDARD")
    
    def test_boundary_just_under_bulky_dimension(self):
        """Test dimension just under 150 cm."""
        self.assertEqual(sort(149.9, 50, 50, 10), "STANDARD")
    
    def test_boundary_just_under_heavy(self):
        """Test mass just under 20 kg."""
        self.assertEqual(sort(50, 50, 50, 19.9), "STANDARD")
    
    def test_boundary_all_at_upper_standard_limit(self):
        """Test package at the upper limit of standard classification."""
        self.assertEqual(sort(149, 149, 19, 19), "STANDARD")
    
    # Edge Cases: Floating Point Numbers
    def test_float_dimensions(self):
        """Test with floating point dimensions."""
        self.assertEqual(sort(50.5, 50.5, 50.5, 10.5), "STANDARD")
    
    def test_float_at_boundary(self):
        """Test floating point at exact boundary."""
        self.assertEqual(sort(150.0, 50.0, 50.0, 20.0), "REJECTED")
    
    # Edge Cases: Very Small Values
    def test_very_small_package(self):
        """Test a very small package."""
        self.assertEqual(sort(1, 1, 1, 0.1), "STANDARD")
    
    def test_minimal_dimensions(self):
        """Test minimal positive dimensions."""
        self.assertEqual(sort(0.01, 0.01, 0.01, 0.01), "STANDARD")
    
    # Edge Cases: Very Large Values
    def test_extremely_large_package(self):
        """Test an extremely large package."""
        self.assertEqual(sort(1000, 1000, 1000, 10), "SPECIAL")
    
    def test_extremely_heavy_package(self):
        """Test an extremely heavy package."""
        self.assertEqual(sort(10, 10, 10, 10000), "SPECIAL")
    
    # Error Handling: Invalid Inputs
    def test_negative_width(self):
        """Test that negative width raises ValueError."""
        with self.assertRaises(ValueError):
            sort(-10, 50, 50, 10)
    
    def test_negative_height(self):
        """Test that negative height raises ValueError."""
        with self.assertRaises(ValueError):
            sort(50, -10, 50, 10)
    
    def test_negative_length(self):
        """Test that negative length raises ValueError."""
        with self.assertRaises(ValueError):
            sort(50, 50, -10, 10)
    
    def test_negative_mass(self):
        """Test that negative mass raises ValueError."""
        with self.assertRaises(ValueError):
            sort(50, 50, 50, -10)
    
    def test_zero_width(self):
        """Test that zero width raises ValueError."""
        with self.assertRaises(ValueError):
            sort(0, 50, 50, 10)
    
    def test_zero_height(self):
        """Test that zero height raises ValueError."""
        with self.assertRaises(ValueError):
            sort(50, 0, 50, 10)
    
    def test_zero_length(self):
        """Test that zero length raises ValueError."""
        with self.assertRaises(ValueError):
            sort(50, 50, 0, 10)
    
    def test_zero_mass(self):
        """Test that zero mass raises ValueError."""
        with self.assertRaises(ValueError):
            sort(50, 50, 50, 0)
    
    def test_string_input(self):
        """Test that string input that can be converted works."""
        self.assertEqual(sort("50", "50", "50", "10"), "STANDARD")
    
    def test_invalid_string_input(self):
        """Test that non-numeric string raises TypeError."""
        with self.assertRaises(TypeError):
            sort("abc", 50, 50, 10)
    
    def test_none_input(self):
        """Test that None input raises TypeError."""
        with self.assertRaises(TypeError):
            sort(None, 50, 50, 10)
    
    # Real-world Scenarios
    def test_typical_small_box(self):
        """Test dimensions of a typical small shipping box."""
        # 30cm x 20cm x 15cm, 2kg
        self.assertEqual(sort(30, 20, 15, 2), "STANDARD")
    
    def test_typical_large_box(self):
        """Test dimensions of a typical large shipping box."""
        # 60cm x 40cm x 40cm, 15kg
        self.assertEqual(sort(60, 40, 40, 15), "STANDARD")
    
    def test_furniture_package(self):
        """Test a furniture package (long but light)."""
        # 180cm x 40cm x 30cm, 15kg
        self.assertEqual(sort(180, 40, 30, 15), "SPECIAL")
    
    def test_appliance_package(self):
        """Test an appliance package (heavy but not bulky)."""
        # 80cm x 60cm x 60cm, 45kg
        self.assertEqual(sort(80, 60, 60, 45), "SPECIAL")
    
    def test_industrial_equipment(self):
        """Test industrial equipment (both large and heavy)."""
        # 200cm x 150cm x 100cm, 500kg
        self.assertEqual(sort(200, 150, 100, 500), "REJECTED")


class TestPackageSorterIntegration(unittest.TestCase):
    """Integration tests to verify overall behavior."""
    
    def test_classification_distribution(self):
        """Test that packages are distributed across all three categories."""
        test_cases = [
            (50, 50, 50, 10, "STANDARD"),
            (150, 50, 50, 10, "SPECIAL"),
            (50, 50, 50, 20, "SPECIAL"),
            (150, 50, 50, 20, "REJECTED"),
        ]
        
        results = {"STANDARD": 0, "SPECIAL": 0, "REJECTED": 0}
        
        for width, height, length, mass, expected in test_cases:
            result = sort(width, height, length, mass)
            self.assertEqual(result, expected)
            results[result] += 1
        
        # Verify all three categories were used
        self.assertGreater(results["STANDARD"], 0)
        self.assertGreater(results["SPECIAL"], 0)
        self.assertGreater(results["REJECTED"], 0)


def run_tests_with_summary():
    """Run tests and print a summary."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    suite.addTests(loader.loadTestsFromTestCase(TestPackageSorter))
    suite.addTests(loader.loadTestsFromTestCase(TestPackageSorterIntegration))
    
    # Run tests with verbose output
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("=" * 70)
    
    return result.wasSuccessful()


if __name__ == "__main__":
    run_tests_with_summary()

