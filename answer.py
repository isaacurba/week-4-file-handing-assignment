# File Handling & Error Handling 

# Step 1: Create a test file (if you don't have one)
with open("input.txt", "w") as f:
    f.write("Hello, Python world!\nLearning file handling is fun.")
print("📁 'input.txt' created successfully!")

# Step 2: Ask user for a filename
filename = input("Enter the name of the file to read: ")

# Step 3: Try to open, read, modify, and save content
try:
    with open(filename, "r") as file:
        content = file.read()
        print("\n✅ File read successfully!\n")
        print("Original Content:\n", content)

        # Modify the content (example: uppercase)
        modified_content = content.upper()

        # Save the modified content to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)

        print(f"\n✅ Modified content written to '{new_filename}'")

except FileNotFoundError:
    print("❌ Error: The file does not exist. Please check the filename and try again.")
except PermissionError:
    print("❌ Error: You do not have permission to read this file.")
except Exception as e:
    print("❌ An unexpected error occurred:", e)
