class Numbers:

    def even_odd(self, start,end):
        for ele in range(start, end):
            if ele%2 == 0:
                print("even number")
            else:
                print("Odd number")

    num = Numbers()
    num.even_odd(start:10,end:20)