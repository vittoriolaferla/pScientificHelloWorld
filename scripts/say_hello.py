#This program says hello to people who are taking a certain course. It is an example of how to separate data and code into different pillars.


#It is the data itselft about the program
#It should go into the pillar data
people = [
  {"name": "Jon Doe", "courses": ["math1", "pSciComp", "physics1"]},
  {"name": "Leonardo Da Vinci", "courses": ["math99", "cosmology7"]},
  {"name": "Mona Lisa", "courses": ["linalg3", "pSciComp"]},
]

#This is configuration data for the program
#It should go into the configuration pillar
course = 'pSciComp'

#This is the code that does the work of the program
#It should go into the code pillar
greetings = []
for person in people:
    #This is more on the config part
    if course in person['courses']:
        greetings.append(f"Hello {person['name']}\n")
#This is the output of the program
#This is should be sonething that should stay into the env file
with open('data/final/greeting.txt', 'w') as f:
  #This is jsut code
    f.writelines(greetings)
