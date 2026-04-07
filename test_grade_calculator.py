#!/usr/bin/env python3
"""
Test script for Grade Calculator
Run this to test the grade calculator functionality without user interaction.
"""

from grade_calculator import GradeCalculator, Student

def test_grade_calculator():
    """Test the grade calculator with sample data."""
    print("Testing Grade Calculator...\n")
    
    calculator = GradeCalculator()
    
    # Add subjects
    subjects = ["Mathematics", "English", "Physics", "Chemistry", "Computer Science"]
    calculator.add_subjects(subjects)
    print(f"✓ Added subjects: {', '.join(subjects)}")
    
    # Add students
    students_data = [
        ("John Otieno", "CS/001/24"),
        ("Mary Wanjiku", "CS/002/24"),
        ("Peter Omondi", "CS/003/24"),
        ("Grace Muthoni", "CS/004/24"),
    ]
    
    for name, reg in students_data:
        calculator.add_student(name, reg)
        print(f"✓ Added student: {name} ({reg})")
    
    # Add marks
    marks_data = {
        "CS/001/24": [85, 78, 92, 88, 90],
        "CS/002/24": [72, 68, 75, 70, 82],
        "CS/003/24": [45, 52, 48, 55, 60],
        "CS/004/24": [35, 42, 38, 40, 45],
    }
    
    for student in calculator.students:
        marks = marks_data.get(student.reg_no, [0] * len(subjects))
        for i, subject in enumerate(subjects):
            student.add_mark(subject, marks[i])
        print(f"✓ Added marks for: {student.name}")
    
    # Calculate and display
    calculator.calculate_all()
    calculator.display_results()
    
    # Export
    calculator.export_to_json("test_results.json")
    calculator.export_to_csv("test_results.csv")
    
    print("\n✓ Test completed successfully!")

if __name__ == "__main__":
    test_grade_calculator()