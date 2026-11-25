# Day 7 - Mixed Python Quiz (Week 1 Self-Check)

questions = [
    {
        "q": "What is the type of (5) without a comma?",
        "options": "A) tuple  B) int  C) list",
        "ans": "B",
        "why": "(5) is just grouping parentheses; a single-item tuple needs (5,)."
    },
    {
        "q": "What does '  hello  '.strip().upper() return?",
        "options": "A) 'HELLO'  B) '  HELLO  '  C) 'hello'",
        "ans": "A",
        "why": "strip() removes leading/trailing spaces, then upper() capitalizes."
    },
    {
        "q": "What happens if you do b = a on a list and call b.append(10)?",
        "options": "A) Only b changes  B) Both a and b change  C) Error",
        "ans": "B",
        "why": "b = a copies the reference, not the list itself."
    },
    {
        "q": "Which method safely gets a dict key without crashing if missing?",
        "options": "A) d[key]  B) d.find(key)  C) d.get(key)",
        "ans": "C",
        "why": "d.get(key) returns None (or a default) instead of KeyError."
    },
    {
        "q": "In def f(*args, **kwargs), what type is args?",
        "options": "A) list  B) dict  C) tuple",
        "ans": "C",
        "why": "*args collects extra positional arguments as a tuple."
    }
]

score = 0
print("=== Week 1 Quick Revision Quiz ===\n")

for idx, item in enumerate(questions, start=1):
    print(f"Q{idx}. {item['q']}")
    print(f"   {item['options']}")
    # Using stored answer for quick non-blocking review run
    print(f"   Answer: {item['ans']} -> {item['why']}\n")
    score += 1

print(f"Reviewed {score}/{len(questions)} Week 1 concepts!")
