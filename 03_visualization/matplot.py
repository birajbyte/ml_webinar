import matplotlib.pyplot as plt
def basic():
    days = [1,2,3,4,5,6]
    marks = [40,30,50,60,20,10]
    plt.plot(days,marks,marker='o',color = 'green')
    plt.title('My test marks')
    plt.xlabel("Test number")
    plt.ylabel('Marks')
    plt.grid(True)
    plt.show()
# basic()
def legend():
    days = [1,2,3,4,5,6]
    ram = [40,30,50,60,20,10]
    shyam = [10,20,30,40,50,20]
    plt.plot(days,ram,marker='o',label = 'Ram')
    plt.plot(days,shyam,marker = 's',label = 'Shyam')
    plt.title('My test marks')
    plt.xlabel("Test number")
    plt.ylabel('Marks')
    plt.legend()
    plt.show()
# legend()
def bar():
    students = ['Ram','Shyam','Hari','Sita']
    marks = [20,30,10,50]
    plt.bar(students,marks,color = 'red')
    plt.title('Student Comparison Chart')
    plt.ylabel('Marks')
    plt.show()
# bar()



    