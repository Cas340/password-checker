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
