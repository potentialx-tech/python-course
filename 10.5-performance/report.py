# Measure before you optimize: cProfile
import cProfile
import pstats
import random


def generate_emails(n: int) -> list[str]:
    random.seed(10)
    numbers = [random.randint(1, n) for _ in range(n)]
    return [f" Customer{x}@Mail.COM" for x in numbers]


def normalize(emails: list[str]) -> list[str]:
    return [e.strip().lower() for e in emails]


def remove_duplicates(emails: list[str]) -> list[str]:
    unique: list[str] = []
    seen: set[str] = set()
    for e in emails:
        if e not in seen:
            seen.add(e)
            unique.append(e)
    return unique


def main() -> None:
    emails = normalize(generate_emails(10_000))
    unique = remove_duplicates(emails)
    print(f"Unique emails: {len(unique)}")


with cProfile.Profile() as profile:
    main()
pstats.Stats(profile).sort_stats("tottime").print_stats("report.py")
