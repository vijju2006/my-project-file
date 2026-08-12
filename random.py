import random
print("random integer:",random.randint(1,1000))
print("raandom number from range:",random.randrange(1,50))
print("random float",random.random())
print("random decimal",random.uniform(1,10))
fruits=["apple","banana","mango","orange","grapes"]
print("random 3 fruits:",random.choice(fruits,k=3))
numbers=[10,20,30,40,50]
random.shuffle(numbers)
print("shuffled list:",numbers)
print("random sample:",random.sample(numbers,3))