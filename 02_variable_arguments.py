def average (*args):
    return sum(args) / len(args) if args else 0.0

print(average(10, 20, 30, 40, 50))


def largest(*args):
    return max(args)

print(largest(12, 45, 78, 23, 56))

def even_numbers(*args):
    result = []
    for number in args:
        if number % 2 == 0:
            result.append(number)
    return result

print(even_numbers(1, 2, 3, 4, 5, 6))

def employee(**kwargs):
    print(kwargs)
employee(name="Alex", role="AI Engineer", salary=50000)

def numeric_values(**kwargs):
    result = []
    for number in kwargs.values():
        if isinstance(number, (int, float)):
            result.append(number)
    return result
print(numeric_values(name="Alex", age=22, score=95.5))

def model_report(model_name, *scores, **settings):
    total = 0
    for score in scores:
        total += score

    average = total / len(scores) if scores else 0.0

    return {
        "model": model_name,
        "average_accuracy": average,
        "settings": settings
    }

print(model_report(
    "Model A", 80, 90, 100,
    temperature=0.7,
    max_tokens=500
))
