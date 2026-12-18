a = int(input())
b = int(input())

def are_same_object(object_a, object_b):
    return object_a is object_b

print(are_same_object(a, b))