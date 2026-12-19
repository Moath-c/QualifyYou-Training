def gaps(required, known):
    needed = {s.strip().lower() for s in required}
    have = {s.strip().lower() for s in known}
    return sorted(needed - have)

print(gaps(["Python", "SQL"], ["python"]))
assert gaps(["Python", "SQL"], ["python"]) == ["sql"]
assert gaps([" SQL ", "sql"], []) == ["sql"]
assert gaps(["SQL"], [" sql "]) == []
assert gaps(["SQL", "Git"], []) == ["git", "sql"]
assert gaps(["Java", "JAVA", " Python "], ["python"]) == ["java"]