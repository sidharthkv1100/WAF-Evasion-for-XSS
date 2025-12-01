import random
import string

def generate_test_strings():
    base_inputs = [
        "hello",
        "sample",
        "test123",
        "normal_text"
    ]
    
    # harmless transformations (no payloads, no bypass)
    transformations = [
        lambda x: x.upper(),
        lambda x: x.lower(),
        lambda x: f"--{x}--",
        lambda x: f"[{x}]",
        lambda x: f"{{{x}}}",
        lambda x: "".join(reversed(x)),
        lambda x: x + random.choice(string.punctuation),
        lambda x: x.replace("e", "3"),
        lambda x: x.encode("unicode_escape").decode(),
        lambda x: f"{x}_{random.randint(100,999)}",
    ]

    results = []

    for base in base_inputs:
        for transform in transformations:
            results.append(transform(base))

    return results

if __name__ == "__main__":
    items = generate_test_strings()
    for item in items:
        print(item)
