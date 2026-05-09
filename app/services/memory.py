memory = []

def store(objects):
    memory.extend(objects)

def recall():
    return list(set(memory))