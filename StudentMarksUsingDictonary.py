# Create a dictionary where student names are keys and marks are values
students = {
    "Anusha": 100,
    "Rahul": 55,
    "Sneha": 91,
    "Arjun": 67
}

# Ask the user to input a student's name
name = input("Enter the student's name: ")

# Check if the student's name exists in the dictionary
if name in students:
    # Retrieve and display the corresponding marks
    print(f"{name}'s marks: {students[name]}")
else:
    # Display a message if the student's name is not found
    print("Student not found.")
