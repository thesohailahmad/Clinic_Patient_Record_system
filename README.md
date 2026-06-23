# 🏥 Clinic Patient Records System

A command-line Python application for managing patient records in a clinic. Built using Object-Oriented Programming (OOP) principles with a focus on encapsulation through getters and setters.


## 📋 Features

- Register a clinic with a custom name
- Add multiple patients with full validation
- View all registered patients
- Search patient by name
- Calculate BMI and display health category
- View total patient count
- Save patient records to a JSON file
- Load patient records from a JSON file

## 🧠 OOP Concepts Used

| Concept | Where Applied |
|---|---|
| **Encapsulation** | All attributes are private (`__name`, `__age`, etc.) |
| **Getters** | `@property` decorators on all attributes |
| **Setters** | `@<attr>.setter` with full validation |
| **Class Composition** | `Clinic` class manages a list of `Patient` objects |
| **Abstraction** | Internal logic hidden behind clean method interfaces |

---

## 📁 Project Structure

```
clinic-patient-records/
│
├── patient.py        # Main application file
├── patients.json     # Auto-generated when records are saved
└── README.md
```

## 💻 How to Run

```bash
python patient.py
```

## 👨‍💻 Author

**Sohail Ahmad**
BS Software Engineering — Virtual University of Pakistan
GitHub: [github.com/thesohailahmad](https://github.com/thesohailahmad)
