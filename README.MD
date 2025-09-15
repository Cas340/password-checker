# 🔑 Password Strength Checker

## 📌 Overview
A **Python-based cybersecurity tool** that evaluates password strength using entropy scoring, weak pattern detection, and a 10k breached password list. Built for practical password auditing and portfolio demonstration.

The tool provides:
- Entropy estimate (bits) for brute-force resistance
- Detection of weak patterns (repeats, sequences, keyboard shortcuts, leetspeak)
- Compromised password flagging using a local 10k breached list
- Actionable feedback to improve weak passwords
- Batch scanning, random sampling for demos, and CSV reporting

---

## ⚙️ Features
- ✅ Entropy-based scoring  
- ✅ Weak pattern detection  
- ✅ Compromised password lookup (10k list)  
- ✅ Actionable feedback for users  
- ✅ Batch mode with CSV export  
- ✅ Random sampling (`--sample N`) for demo runs  

---

## 🚀 Usage

From the project directory:

### Quick demo (built-in examples)
```bash
python password_checker.py

Random sample of 10 from the 10k list
python password_checker.py -i common_passwords.txt -b common_passwords.txt -s 10

Full scan of the 10k list → CSV report
python password_checker.py -i common_passwords.txt -b common_passwords.txt -o report_10k.csv --no-color

Custom file (e.g., demo_passwords.txt)
python password_checker.py -i demo_passwords.txt -b common_passwords.txt --no-color

### 📊 Example Output
password123          -> ❌ Weak  (entropy≈62.0 bits, score=2)
  suggestions: Add uppercase letters.; Add special characters.; Avoid common words.
dogface              -> ❌ Compromised  (entropy≈32.9 bits, score=1, compromised)
  suggestions: Use 12+ characters.; Add uppercase letters.; Add digits.; Add special characters.
Cyb3r$ecure!         -> ✅ Strong  (entropy≈78.8 bits, score=6)

| password      | label         | entropy\_bits | score | compromised | suggestions                            |
| ------------- | ------------- | ------------- | ----- | ----------- | -------------------------------------- |
| password123   | ❌ Weak        | 62.0          | 2     | yes         | Add uppercase; Add special chars       |
| dogface       | ❌ Compromised | 32.9          | 1     | yes         | Use 12+ chars; Add digits; Add special |
| Cyb3r\$ecure! | ✅ Strong      | 78.8          | 6     | no          |                                        |

