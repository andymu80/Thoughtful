"""
Package Sorting Module for Thoughtful's Robotic Automation Factory

This module contains the logic to classify packages based on their dimensions
and mass, dispatching them to the appropriate stack.
"""

from typing import Union


def sort(width: Union[int, float], height: Union[int, float], 
         length: Union[int, float], mass: Union[int, float]) -> str:
    """
    Sort packages into stacks based on their volume and mass.
    
    A package is classified as:
    - BULKY: if volume >= 1,000,000 cm³ OR any dimension >= 150 cm
    - HEAVY: if mass >= 20 kg
    
    Dispatch rules:
    - STANDARD: packages that are neither bulky nor heavy
    - SPECIAL: packages that are either bulky OR heavy (but not both)
    - REJECTED: packages that are both bulky AND heavy
    
    Args:
        width (int|float): Width of the package in centimeters
        height (int|float): Height of the package in centimeters
        length (int|float): Length of the package in centimeters
        mass (int|float): Mass of the package in kilograms
    
    Returns:
        str: Stack name where the package should be dispatched
             ("STANDARD", "SPECIAL", or "REJECTED")
    
    Raises:
        ValueError: If any dimension or mass is negative or zero
        TypeError: If any parameter is not a number
    
    Examples:
        >>> sort(100, 100, 100, 10)
        'STANDARD'
        >>> sort(200, 100, 100, 10)
        'SPECIAL'
        >>> sort(200, 100, 100, 25)
        'REJECTED'
    """
    # Input validation
    try:
        width = float(width)
        height = float(height)
        length = float(length)
        mass = float(mass)
    except (TypeError, ValueError) as e:
        raise TypeError(f"All parameters must be numeric values: {e}")
    
    if width <= 0 or height <= 0 or length <= 0:
        raise ValueError("Dimensions must be positive values")
    
    if mass <= 0:
        raise ValueError("Mass must be a positive value")
    
    # Calculate volume
    volume = width * height * length
    
    # Determine if package is bulky
    is_bulky = volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150
    
    # Determine if package is heavy
    is_heavy = mass >= 20
    
    # Dispatch logic
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"


if __name__ == "__main__":
    # Example usage
    print("Example Package Classifications:")
    print("-" * 50)
    
    examples = [
        (50, 50, 50, 10, "Small standard package"),
        (150, 50, 50, 10, "Bulky by dimension"),
        (100, 100, 100, 10, "Bulky by volume"),
        (50, 50, 50, 20, "Heavy package"),
        (150, 50, 50, 20, "Bulky and heavy"),
        (100, 100, 101, 20, "Bulky by volume and heavy"),
    ]
    
    for width, height, length, mass, description in examples:
        result = sort(width, height, length, mass)
        print(f"{description}:")
        print(f"  Dimensions: {width}x{height}x{length} cm, Mass: {mass} kg")
        print(f"  → {result}")
        print()

