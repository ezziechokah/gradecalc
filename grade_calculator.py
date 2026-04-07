#!/usr/bin/env python3
"""
Student Grade Calculator
A command-line application that calculates final grades based on student marks.
Features input validation and comprehensive error handling.
"""

import sys
import json
import os
from datetime import datetime
from typing import List, Dict, Optional, Tuple

class Student:
    """Class to represent a student with their marks."""
    
    def __init__(self, name: str, reg_no: str):
        self.name = name
        self.reg_no = reg_no
        self.marks: Dict[str, float] = {}
        self.total = 0.0
        self.average = 0.0
        self.grade = ''
        self.remark = ''
    
    def add_mark(self, subject: str, mark: float):
        """Add a mark for a subject."""
        if 0 <= mark <= 100:
            self.marks[subject] = mark
        else:
            raise ValueError(f"Mark must be between 0 and 100. Got: {mark}")
    
    def calculate_results(self):
        """Calculate total, average, grade, and remark."""
        if not self.marks:
            raise ValueError("No marks added for this student")
        
        self.total = sum(self.marks.values())
        self.average = self.total / len(self.marks)
        
        # Determine grade based on average
        if self.average >= 70:
            self.grade = 'A'
            self.remark = 'Excellent'
        elif self.average >= 60:
            self.grade = 'B'
            self.remark = 'Very Good'
        elif self.average >= 50:
            self.grade = 'C'
            self.remark = 'Good'
        elif self.average >= 40:
            self.grade = 'D'
            self.remark = 'Pass'
        else:
            self.grade = 'F'
            self.remark = 'Fail'
    
    def to_dict(self) -> dict:
        """Convert student data to dictionary for JSON export."""
        return {
            'name': self.name,
            'reg_no': self.reg_no,
            'marks': self.marks,
            'total': self.total,
            'average': round(self.average, 2),
            'grade': self.grade,
            'remark': self.remark
        }


class GradeCalculator:
    """Main grade calculator class managing multiple students."""
    
    def __init__(self):
        self.students: List[Student] = []
        self.subjects: List[str] = []
    
    def add_student(self, name: str, reg_no: str) -> Student:
        """Add a new student to the system."""
        # Check for duplicate registration number
        if any(s.reg_no == reg_no for s in self.students):
            raise ValueError(f"Student with registration number {reg_no} already exists")
        
        student = Student(name, reg_no)
        self.students.append(student)
        return student
    
    def add_subjects(self, subjects: List[str]):
        """Set the list of subjects for all students."""
        self.subjects = subjects
    
    def input_marks(self, student: Student):
        """Input marks for a specific student."""
        print(f"\n--- Entering marks for {student.name} ({student.reg_no}) ---")
        
        for subject in self.subjects:
            while True:
                try:
                    mark_input = input(f"  {subject}: ").strip()
                    if not mark_input:
                        print("    Input cannot be empty. Please try again.")
                        continue
                    
                    mark = float(mark_input)
                    student.add_mark(subject, mark)
                    break
                    
                except ValueError as e:
                    print(f"    Invalid input: {e}")
                except KeyboardInterrupt:
                    print("\n\nOperation cancelled by user.")
                    sys.exit(0)
    
    def calculate_all(self):
        """Calculate results for all students."""
        if not self.subjects:
            raise ValueError("No subjects defined. Please add subjects first.")
        
        for student in self.students:
            try:
                if len(student.marks) != len(self.subjects):
                    print(f"Warning: {student.name} has incomplete marks. Skipping calculation.")
                    continue
                student.calculate_results()
            except ValueError as e:
                print(f"Error calculating results for {student.name}: {e}")
    
    def display_results(self):
        """Display results in a formatted table."""
        if not self.students:
            print("\nNo students in the system.")
            return
        
        print("\n" + "=" * 100)
        print("STUDENT GRADE REPORT")
        print("=" * 100)
        print(f"{'Reg No':<15} {'Student Name':<25} {'Total':<8} {'Avg':<8} {'Grade':<8} {'Remark':<15}")
        print("-" * 100)
        
        for student in self.students:
            if student.grade:  # Only show calculated students
                print(f"{student.reg_no:<15} {student.name:<25} "
                      f"{student.total:<8.0f} {student.average:<8.2f} "
                      f"{student.grade:<8} {student.remark:<15}")
        
        print("=" * 100)
        
        # Statistics
        if self.students:
            grades = [s.grade for s in self.students if s.grade]
            if grades:
                print(f"\nSTATISTICS:")
                print(f"  Total students processed: {len(grades)}")
                print(f"  Average class score: {sum(s.average for s in self.students if s.grade) / len(grades):.2f}")
                print(f"  Pass rate: {sum(1 for s in self.students if s.grade and s.grade != 'F') / len(grades) * 100:.1f}%")
                print(f"  Grade distribution:")
                for grade in ['A', 'B', 'C', 'D', 'F']:
                    count = sum(1 for s in self.students if s.grade == grade)
                    if count > 0:
                        print(f"    {grade}: {count} student(s)")
    
    def export_to_json(self, filename: str = None):
        """Export results to JSON file."""
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"grade_report_{timestamp}.json"
        
        data = {
            'generated_at': datetime.now().isoformat(),
            'subjects': self.subjects,
            'students': [s.to_dict() for s in self.students if s.grade]
        }
        
        try:
            with open(filename, 'w') as f:
                json.dump(data, f, indent=4)
            print(f"\n[*] Results exported to {filename}")
            return filename
        except Exception as e:
            print(f"[!] Failed to export results: {e}")
            return None
    
    def export_to_csv(self, filename: str = None):
        """Export results to CSV file."""
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"grade_report_{timestamp}.csv"
        
        try:
            import csv
            with open(filename, 'w', newline='') as f:
                writer = csv.writer(f)
                
                # Write header
                header = ['Registration Number', 'Student Name', 'Total', 'Average', 'Grade', 'Remark']
                writer.writerow(header)
                
                # Write data
                for student in self.students:
                    if student.grade:
                        writer.writerow([
                            student.reg_no,
                            student.name,
                            student.total,
                            round(student.average, 2),
                            student.grade,
                            student.remark
                        ])
            
            print(f"\n[*] Results exported to {filename}")
            return filename
        except Exception as e:
            print(f"[!] Failed to export results: {e}")
            return None


def clear_screen():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_menu():
    """Print the main menu."""
    print("\n" + "=" * 50)
    print("STUDENT GRADE CALCULATOR")
    print("=" * 50)
    print("1. Add Student")
    print("2. Add Subjects")
    print("3. Enter Marks")
    print("4. Calculate Results")
    print("5. Display Results")
    print("6. Export Results (JSON)")
    print("7. Export Results (CSV)")
    print("8. Clear All Data")
    print("9. Exit")
    print("=" * 50)


def main():
    """Main program loop."""
    calculator = GradeCalculator()
    
    while True:
        try:
            print_menu()
            choice = input("\nEnter your choice (1-9): ").strip()
            
            if choice == '1':
                # Add student
                clear_screen()
                print("\n--- ADD NEW STUDENT ---")
                name = input("Student Name: ").strip()
                reg_no = input("Registration Number: ").strip().upper()
                
                if not name or not reg_no:
                    print("[!] Name and Registration Number cannot be empty.")
                    continue
                
                try:
                    calculator.add_student(name, reg_no)
                    print(f"[✓] Student {name} ({reg_no}) added successfully.")
                except ValueError as e:
                    print(f"[!] {e}")
            
            elif choice == '2':
                # Add subjects
                clear_screen()
                print("\n--- ADD SUBJECTS ---")
                print("Enter subject names separated by commas (e.g., Mathematics, English, Physics)")
                subjects_input = input("Subjects: ").strip()
                
                if subjects_input:
                    subjects = [s.strip() for s in subjects_input.split(',')]
                    calculator.add_subjects(subjects)
                    print(f"[✓] Added {len(subjects)} subject(s): {', '.join(subjects)}")
                else:
                    print("[!] No subjects entered.")
            
            elif choice == '3':
                # Enter marks
                clear_screen()
                if not calculator.subjects:
                    print("[!] Please add subjects first (Option 2).")
                    continue
                
                if not calculator.students:
                    print("[!] No students in the system. Please add students first (Option 1).")
                    continue
                
                print("\n--- ENTER MARKS ---")
                print(f"Subjects: {', '.join(calculator.subjects)}")
                print("\nSelect a student:")
                
                for i, student in enumerate(calculator.students, 1):
                    print(f"  {i}. {student.name} ({student.reg_no})")
                print("  0. Back to main menu")
                
                try:
                    selection = int(input("\nEnter student number: "))
                    if selection == 0:
                        continue
                    elif 1 <= selection <= len(calculator.students):
                        student = calculator.students[selection - 1]
                        calculator.input_marks(student)
                        print(f"[✓] Marks entered for {student.name}")
                    else:
                        print("[!] Invalid selection.")
                except ValueError:
                    print("[!] Please enter a valid number.")
            
            elif choice == '4':
                # Calculate results
                clear_screen()
                if not calculator.subjects:
                    print("[!] Please add subjects first (Option 2).")
                    continue
                
                calculator.calculate_all()
                print("[✓] Results calculated successfully.")
            
            elif choice == '5':
                # Display results
                clear_screen()
                calculator.display_results()
                input("\nPress Enter to continue...")
            
            elif choice == '6':
                # Export to JSON
                clear_screen()
                calculator.calculate_all()  # Ensure calculations are up to date
                filename = input("Enter filename (leave blank for auto-generated): ").strip()
                if not filename:
                    filename = None
                calculator.export_to_json(filename)
                input("\nPress Enter to continue...")
            
            elif choice == '7':
                # Export to CSV
                clear_screen()
                calculator.calculate_all()  # Ensure calculations are up to date
                filename = input("Enter filename (leave blank for auto-generated): ").strip()
                if not filename:
                    filename = None
                calculator.export_to_csv(filename)
                input("\nPress Enter to continue...")
            
            elif choice == '8':
                # Clear all data
                clear_screen()
                confirm = input("Are you sure you want to clear all data? (y/N): ").strip().lower()
                if confirm == 'y':
                    calculator = GradeCalculator()
                    print("[✓] All data cleared.")
            
            elif choice == '9':
                # Exit
                clear_screen()
                print("Thank you for using Student Grade Calculator!")
                print("Developed by Kevin Kipkirui - University of Kabianga")
                sys.exit(0)
            
            else:
                print("[!] Invalid choice. Please enter a number between 1 and 9.")
        
        except KeyboardInterrupt:
            print("\n\nExiting...")
            sys.exit(0)
        except Exception as e:
            print(f"\n[!] An unexpected error occurred: {e}")
            input("Press Enter to continue...")


if __name__ == "__main__":
    main()