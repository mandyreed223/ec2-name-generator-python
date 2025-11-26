# Import the random module to generate random characters
import random
# Import the string module to access letters and digits
import string

# List of departments allowed to use this generator
allowed_departments = ["marketing", "accounting", "finops"]

# Ask the user how many EC2 names they want to generate
ec2_instances = int(input("How many EC2 instances do you wish to name?\n"))

# Ask the user what department they are from
department_name = input("Enter your department (Marketing, Accounting, FinOps): ")

# Convert department input to lowercase for easy comparison
department_name = department_name.lower()

# Check if the department is allowed to use this generator
if department_name not in allowed_departments:
    # Print message if department is not approved
    print("This department is not approved to use the EC2 Name Generator.")
    # Stop the script so no names are generated
    exit()

# Loop as many times as the number of EC2 instances requested
for i in range(ec2_instances):
    # Generate 6 random uppercase letters
    random_letters = ''.join(random.choices(string.ascii_uppercase, k=6))
    # Generate 3 random digits
    random_digits = ''.join(random.choices(string.digits, k=3))
    # Build the final EC2 name using department + random characters
    ec2_name = department_name.capitalize() + "-" + random_letters + random_digits
    # Print the generated EC2 name
    print(ec2_name)



