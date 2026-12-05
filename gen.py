# def square_number(nums):
#     # for i in nums:
#     #     yield (i * i)
#     pass
#
#
# my_nums = (i*i for i in [1, 2, 3, 4, 5])
#
# for num in my_nums:
#     print(num)
import random
import time

names = ['John', 'Corey', 'Adam', 'Steve', 'Rick', 'Thomas']
majors = ['Math', 'Engineering', 'CompSci', 'Arts', 'Business']

def people_list(num_people):
    result = []
    for i in range(1, num_people + 1):
        person = {
            'id': i,
            'name': random.choice(names),
            'major': random.choice(majors)
        }
        result.append(person)
    return result

def people_generator(num_people):
    for i in range(1,num_people + 1):
        person = {
            'id': i,
            'name': random.choice(names),
            'major': random.choice(majors)
        }
        yield person

people = people_generator(20)
pep = people_list(20)

for pe in people:
    print(pe)

# for p in pep:
#     print(p)

