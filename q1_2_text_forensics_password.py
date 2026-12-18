"""Unit 1 - Text forensics and password strength auditor."""
import re
from collections import Counter

def analyze_text(text):
    words = re.findall(r"\b[\w']+\b", text)
    sentences = [part for part in re.split(r"[.!?]+", text) if part.strip()]
    print("\n--- TEXT REPORT ---")
    print("Characters (including spaces):", len(text))
    print("Characters (excluding spaces):", len("".join(text.split())))
    print("Words:", len(words))
    print("Sentences:", len(sentences))
    print("Most common words:", Counter(word.lower() for word in words).most_common(5))
    palindromes = [word for word in words if len(word) > 2 and word.lower() == word.lower()[::-1]]
    print("Palindrome words:", palindromes or "None")
    print("Reversed word order:", " ".join(words[::-1]))
    print("Masked emails:", re.sub(r"\b([\w.])[A-Za-z0-9._%+-]*(@[\w.-]+\.[A-Za-z]{2,})", r"\1***\2", text))
    print("Masked phone-like numbers:", re.sub(r"\b\d{7,15}\b", lambda m: "*" * (len(m.group()) - 4) + m.group()[-4:], text))

def password_audit(password):
    checks = {
        "At least 8 characters": len(password) >= 8,
        "Contains uppercase": any(ch.isupper() for ch in password),
        "Contains lowercase": any(ch.islower() for ch in password),
        "Contains a digit": any(ch.isdigit() for ch in password),
        "Contains a special character": any(not ch.isalnum() for ch in password),
    }
    score = sum(checks.values())
    for rule, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'} - {rule}")
    level = "Strong" if score == 5 else "Moderate" if score >= 3 else "Weak"
    print(f"Password score: {score}/5 ({level})")

def main():
    print("TEXT FORENSICS & PASSWORD AUDITOR")
    sample = input("Enter a paragraph for analysis: ").strip()
    if sample:
        analyze_text(sample)
    else:
        print("No text entered; text analysis skipped.")
    password = input("\nEnter a password to audit (input is visible): ")
    password_audit(password)

if __name__ == "__main__":
    main()
