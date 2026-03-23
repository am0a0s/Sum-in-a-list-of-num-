#SUM IN OF A LIST OF NUMBERS
def main():

  my_list = [2,4,6,8,10]
  addition = int(0)

  for x in range(4):
    addition = addition + my_list[x]
    total = addition

    if x == 3:
     print(total)


if __name__ == "__main__":
     main()