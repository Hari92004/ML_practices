# mode 
import statistics as static
data={"name":["Ram","shyam"]}
y=data.get("name")
print(y)
p=[20,30,34,45,23,75,36,3,56,23]
sum=0
count=0
for i in p:
    sum=sum + i
    count=count + 1
print(sum)
print("the total count is ",count)
# mean--------------------------
print("the mean of the numbers is :",sum/count)
# edian------------------------------------
print("the median of the number is :",static.median(p))
# mode-----------------------------------
print("teh mode of teh array is:",static.multimode(p)) 