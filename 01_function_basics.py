tasks = [
    {"id": 1, "completed": True},
    {"id": 2, "completed": False},
    {"id": 3, "completed": True},
    {"id": 4, "completed": False}
]
def unfinished_tasks(tasks):
    result = []
    for task in tasks:                  # task is one dictionary
        if not task["completed"]:       # True when completed is False
            result.append(task["id"])
    return result                       # outside the loop

print(unfinished_tasks(tasks))

numbers = [10, 20, 30, 40, 50]

def average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers) if numbers else 0.0

print(average(numbers))

data = [1, 2, 2, 3, 4, 4, 5]

def remove_duplicates(numbers):
    seen = set()
    result = []
    for num in numbers:
        if num not in seen:
            seen.add(num)
            result.append(num)
    return result

print(remove_duplicates(data))   # [1, 2, 3, 4, 5]

text = "AI is powerful AI is useful"

def count_words(text):
    count={}
    for word in text.lower().split():
        if word in count:
            count[word]+=1
        else:
            count[word]=1

    return count

print(count_words(text))


def discount(val , dis =10):
     return val - val * dis /100

print(discount(1000))
print(discount(1000, 20))

predictions = [0.92, 0.45, 0.87, 0.32, 0.76, 0.95]

def calculate_threshold(predictions,threshold=0.80):
    results = []
    for prediction in predictions:
        if prediction >= threshold :
            results.append(prediction)
    return  results

print(calculate_threshold(predictions))
