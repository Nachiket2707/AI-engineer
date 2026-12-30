def sum_of_all_degit(a,b,c,d):
    return a+b+c+d
numbers = [10, 20, 30, 40]

print(sum_of_all_degit(*numbers))


def passing(name,marks,course):
    return f"{name} scored {marks} in {course}"

student = {
    "name": "Alex",
    "marks": 85,
    "course": "AI Engineering"
}
print(passing(**student))
a = [1, 2, 3]
b = [4, 5, 6]

def upacking(*args):
    return list(args)

print(upacking(*a,*b))


def unpacking2(**kwargs):
    return kwargs
default = {
    "temperature": 0.5,
    "max_tokens": 100
}

custom = {
    "temperature": 0.9,
    "model": "Model A"
}

print(unpacking2(**{**default, **custom}))

def model_report(model_name, *scores, **settings):
    total = 0
    for score in scores:
        total += score
    average = total / len(scores) if scores else 0.0
    return {"model": model_name, "average_accuracy": average, "settings": settings}

scores = [80, 90, 100]
settings = {"temperature": 0.7, "max_tokens": 500}
print(model_report("Model A", *scores, **settings))
