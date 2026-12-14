# Regression with Input
import time
import sys
import matplotlib.pyplot as plt

t = str(input("What is the title for the data? "))
x = eval(input("ENTER x values LIST : "))
tx = str(input("What should the x labels be called? "))

sx = 0
for e in range(0, len(x)):
    sx += x[e]

y = eval(input("ENTER y values LIST : "))
ty = str(input("What should the y labels be called? "))

sy = 0
for r in range(0, len(y)):
    sy += y[r]

n = len(x)
if len(x) != len(y):
    print("ERROR!!! Please provide equal weights for x and y")
elif len(x) == len(y):
    a = [value**2 for value in x]
    sa = 0

    for q in range(0, len(a)):
        sa += a[q]
    b = []
    for k in range(0, len(x)):
        b.append(x[k] * y[k])
    sb = 0
    for w in range(0, len(b)):
        sb += b[w]

    if n * sa - sx**2 == 0:
        print("ERROR!!! Regression cannot be calculated.")
    else:
        m = (n * sb - (sx * sy)) / (n * sa - (sx**2))
        c = (sy - (m * sx)) / n

        print('Loading')
        for i in range(6):
            time.sleep(.5)
            sys.stdout.write('.')
            sys.stdout.flush()
        print(" ")
        print("Regression Model Trained")
        print("Ready to predict")

        o = float(input("Enter Value to predict: "))
        p = m * o + c
        print("Predicted value =", p)

        def graph():
            plt.title(t)
            plt.xlabel(tx)
            plt.ylabel(ty)
            plt.scatter(x, y)

            x_line = [min(x), max(x)]
            y_line = [m * value + c for value in x_line]

            plt.plot(x_line, y_line)
            plt.show()

        k = str(input("Do you want equation(y/n) "))
        if k != "y":
            g = str(input("Do you want graph(y/n) "))
            if g != "y":
                print("Thank you")
                print("Created and Developed by Sai Varshith")
            elif g == "y":
                graph()
                print("Thank you")
                print("Created and Developed by Sai Varshith")

        elif k == "y":
            print("The equation is y =", m, "*x +", c)
            g = str(input("Do you want graph(y/n) "))
            if g != "y":
                print("Thank you")
                print("Created and Developed by Sai Varshith")
            elif g == "y":
                graph()
                print("Thank you")
                print("Created and Developed by Sai Varshith")
