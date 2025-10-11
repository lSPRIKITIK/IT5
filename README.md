 
\# Payroll Management System



A desktop-based Payroll Management System built with \*\*Python (PyQt6)\*\* and \*\*SQLite3\*\*.  

It allows employers to \*\*manage employees\*\*, \*\*record attendance\*\*, and \*\*automatically calculate payroll\*\* based on total working hours.



---



\## Setup Instructions



\### 1. Create a Virtual Environment



```bash

python -m venv venv

```



\### 2. Activate the Virtual Environment



For Windows:



```bash

.\\venv\\Scripts\\activate

```



For Mac/Linux:



```bash

source venv/bin/activate

```



\### 3. Install Dependencies



```bash

pip install PyQt6

```



(Or use a requirements.txt file if available.)



\### 4. Run the Application



```bash

python Employer/Emain.py

```



The Employer Page will launch — from there, you can manage employees, attendance, and payroll.



---



\## 📋 Features



\- Add, update, and delete employee records

\- Record attendance (IN, OUT, BREAK, RETURNED, EXCEEDED BREAK)

\- Automatically calculate total hours and payroll

\- Color-coded attendance logs

\- Local data storage using SQLite3



---



\## 🧩 Technologies Used



\- Python 3.10+

\- PyQt6 – GUI framework

\- SQLite3 – local database



