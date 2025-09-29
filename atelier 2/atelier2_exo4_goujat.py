def FizzBuzz(nb_donne):
    for i in range(nb_donne):
        if i % 3 == 0 and i % 4 == 0:
            print('\nFizzBuzz')
        elif i % 3 == 0:
            print('\nFizz')
        elif i % 4 == 0:
            print('\nBuzz')
        else:
            print(i)

FizzBuzz(10)
FizzBuzz(5)
FizzBuzz(16)
