# EC2 Random Name Generator

A Python script that generates unique, AWS-friendly EC2 instance names for **Marketing**, **Accounting**, and **FinOps** teams.

---

## ✨ Features
- Create as many EC2 names as you need  
- Include your department in each name  
- Random letters and numbers ensure uniqueness  
- Validates department input (**Marketing**, **Accounting**, **FinOps** only)  
- **Name format:** `Department-6Letters3Digits`  
  - Example: `Marketing-AZBQRM123`

---

## 🚀 How to Use
1. Run the script:
   ```bash
   python random_name_generator.py
2. Enter the number of EC2 instances you want names for.
3. Enter your department (Marketing, Accounting, FinOps).
4. See your generated EC2 names printed on the screen.
   
       Example output:
   
       Marketing-AZBQRM123
   
       Marketing-XJPLKD987
   
       Marketing-QWERTY456

---

### ⚙️ How It Works

- Ask the user for the number of EC2 names and department
- Check if the department is allowed
- Loop to generate the requested number of names
- Create 6 random uppercase letters
- Create 3 random digits
- Combine department + letters + digits into a unique EC2 name
- Print the results

   
