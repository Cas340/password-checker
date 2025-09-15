import re
import math
import argparse
import csv
import random
from typing import List

# ----- optional color output (auto-off if module missing) -----
try:
    from colorama import Fore, Style, init as color_init
    color_init()
    USE_COLOR = True
except Exception:
    USE_COLOR = False

# ----- patterns & wordlists -----
COMMON_WORDS = {
    "password","qwerty","letmein","admin","welcome","iloveyou","monkey",
    "dragon","baseball","football","login","princess","sunshine"
}
KEYBOARD_PATTERNS = {"qwerty","asdf","zxcv","1q2w3e"}
SEQ_PAT = re.compile(r"(?:0123|1234|2345|3456|4567|5678|6789|abcd|bcde|cdef|defg|qwer|asdf)", re.I)
REPEAT_PAT = re.compile(r"(.)\1{2,}")  # 3+ repeats like 'aaaa'

# ----- helpers -----
def charspace(password: str) -> int:
    classes = [
        (r"[a-z]", 26),
        (r"[A-Z]", 26),
        (r"\d", 10),
        (r"[!@#$%^&*()_\-+=\[\]{};:'\",.<>/?\\|`~]", 33),
        (r"\s", 1),
    ]
    used = 0
    for pat, size in classes:
        if re.search(pat, password):
            used += size
    return used if used else 1

def entropy_bits(password: str) -> float:
    # Rough estimate: len * log2(charspace)
    cs = charspace(password)
    return len(password) * math.log2(cs)

def feedback(password: str) -> List[str]:
    tips = []
    if len(password) < 12: tips.append("Use 12+ characters.")
    if not re.search(r"[A-Z]", password): tips.append("Add uppercase letters.")
    if not re.search(r"[a-z]", password): tips.append("Add lowercase letters.")
    if not re.search(r"\d", password): tips.append("Add digits.")
    if not re.search(r"[!@#$%^&*()_\-+=\[\]{};:'\",.<>/?\\|`~]", password): tips.append("Add special characters.")
    if any(w in password.lower() for w in COMMON_WORDS): tips.append("Avoid common words.")
    if REPEAT_PAT.search(password): tips.append("Avoid repeated characters (e.g., 'aaa').")
    if SEQ_PAT.search(password): tips.append("Avoid sequences (e.g., 'abcd', '1234').")
    if any(k in password.lower() for k in KEYBOARD_PATTERNS): tips.append("Avoid keyboard patterns (e.g., 'qwerty').")
    if re.search(r"(password|p@ssw0rd|passw0rd)", password, re.I): tips.append("Don’t use leetspeak versions of 'password'.")
    return tips

def classify(score: int, ent: float, compromised: bool) -> str:
    if compromised:
        return "❌ Compromised"
    if ent >= 70 and score >= 6:
        return "✅ Strong"
    if ent >= 45 and score >= 4:
        return "⚠️ Medium"
    return "❌ Weak"

def colorize(label: str, text: str) -> str:
    if not USE_COLOR:
        return text
    if "Strong" in label:
        return f"{Fore.GREEN}{text}{Style.RESET_ALL}"
    if "Medium" in label:
        return f"{Fore.YELLOW}{text}{Style.RESET_ALL}"
    return f"{Fore.RED}{text}{Style.RESET_ALL}"

def load_list(path: str) -> set:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return {line.strip().lower() for line in f if line.strip()}
    except FileNotFoundError:
        return set()

def score_password(password: str, compromised_set=None):
    compromised = False
    if compromised_set and password.lower() in compromised_set:
        compromised = True

    score = 0
    # Length
    score += 2 if len(password) >= 12 else (1 if len(password) >= 8 else 0)
    # Variety
    score += 1 if re.search(r"[A-Z]", password) else 0
    score += 1 if re.search(r"[a-z]", password) else 0
    score += 1 if re.search(r"\d", password) else 0
    score += 1 if re.search(r"[!@#$%^&*()_\-+=\[\]{};:'\",.<>/?\\|`~]", password) else 0
    # Penalties
    if any(w in password.lower() for w in COMMON_WORDS): score -= 2
    if REPEAT_PAT.search(password): score -= 1
    if SEQ_PAT.search(password): score -= 1
    if any(k in password.lower() for k in KEYBOARD_PATTERNS): score -= 1

    ent = round(entropy_bits(password), 1)
    label = classify(score, ent, compromised)
    tips = feedback(password)
    return label, ent, tips, score, compromised

def sample_from_file(path: str, n: int) -> list:
    lines = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if s:
                lines.append(s)
    if n >= len(lines):
        return lines
    return random.sample(lines, n)

# ----- CLI -----
def main():
    ap = argparse.ArgumentParser(description="Password Strength Checker with entropy, feedback, batch/CSV, and breached list detection.")
    ap.add_argument("--input", "-i", help="File with passwords to check (one per line). If omitted, uses built-in examples.")
    ap.add_argument("--output", "-o", default="results.csv", help="CSV output path (default: results.csv)")
    ap.add_argument("--breached", "-b", default="common_passwords.txt", help="Local list of common/compromised passwords")
    ap.add_argument("--sample", "-s", type=int, default=0, help="Randomly sample N passwords from --input (for demos)")
    ap.add_argument("--no-color", action="store_true", help="Disable colored output")
    args = ap.parse_args()

    global USE_COLOR
    if args.no_color:
        USE_COLOR = False

    compromised_set = load_list(args.breached)

    if args.input:
        if args.sample and args.sample > 0:
            passwords = sample_from_file(args.input, args.sample)
        else:
            with open(args.input, "r", encoding="utf-8") as f:
                passwords = [line.strip() for line in f if line.strip()]
    else:
        # built-in demo set
        passwords = [
            "password123","qwerty","Casim2025!","Summer2024","P@ssw0rd!",
            "12345678","Admin!23","MyStr0ngPass!","letmein","Cyb3r$ecure!"
        ]

    rows = []
    for pwd in passwords:
        label, ent, tips, score, compromised = score_password(pwd, compromised_set)
        label_colored = colorize(label, label)
        print(f"{pwd:20} -> {label_colored}  (entropy≈{ent} bits, score={score}{', compromised' if compromised else ''})")
        if tips:
            print("  suggestions: " + "; ".join(tips))
        rows.append([pwd, label, ent, score, "yes" if compromised else "no", "; ".join(tips)])

    with open(args.output, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["password","label","entropy_bits","score","compromised","suggestions"])
        w.writerows(rows)
    print(f"\nSaved CSV report to {args.output}")

if __name__ == "__main__":
    main()
