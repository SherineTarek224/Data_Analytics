import numpy as np
#1. Create a 1D NumPy array from 10 to 50 (inclusive) with step 5
a1=np.arange(10,51,5)
print(a1)
#2. Create a 4×6 zero array and fill the third row  index 2with 99
a2=np.zeros((4,6))
a2[2][1]=99
print(a2)
#print element greater than 50
a3 = np.array([12, 45, 7, 19, 88, 3, 56, 91, 24, 67])
print(a3[a3 > 50])
#Create a 5×5 identity matrix and change its main diagonal
a4=np.eye(5)
a4[np.arange(5),np.arange(5)]=[10, 20, 30, 40, 50]
print(a4)

#5
x=np.arange(1,21).reshape(4,5)
print(x[-2:,:])
print(x[:,-1])
print(x[:3,2:])

#6
a5 = np.array([1, 2, 3, 4])
b = np.array([[10], [20], [30]])

r = a5 + b
print(r)
print(r.shape)

#7
data = np.array([150, 220, 90, 300, 180, 45])
data=data-data.min()/(data.max()-data.min)
print(data)

#8

z_score = (data - data.mean()) / data.std()
print(z_score)

#9
mat = np.array([
    [4, 8, 1, 12],
    [7, 3, 9, 5],
    [11, 2, 6, 10],
    [15, 0, 14, 13]
])
row_means=mat.mean(axis=1)
print(row_means)
col_sum=mat.sum(axis=0)
print(col_sum)
max_val = mat.max()
position = np.unravel_index(mat.argmax(), mat.shape)
print(max_val)
print(position)
#10
arr = np.arange(36).reshape(3, 4, 3)
print(arr)

#11
arr = np.arange(1, 17).reshape(4, 4)

rev = arr[::-1, ::-1]

print(rev)

#12
ages = np.array([23, 45, 19, 34, 28, 51, 17, 39])
names = np.array(["Ali", "Sara", "Omar", "Lina", "Khaled", "Nour", "Yara", "Hassan"])

res = names[(ages >= 25) & (ages <= 40)]

print(res)

#13
ages[ages < 20] = 20
print(ages)

#14
np.random.seed(123)
r=np.random.randint(1,101,(6,6))
print(r)

#15
numbers = np.random.normal(100, 15, 10)

print(numbers)

#16
colors = ["red", "blue", "green", "yellow", "purple"]

selected = np.random.choice(colors, 3, replace=False)

print(selected)
#17
arr = np.arange(1, 21)

np.random.shuffle(arr)

print(arr)