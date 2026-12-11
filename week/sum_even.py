# Write sum_even(nums) that returns the sum of the even numbers.
'''
def sum_even(nums):
    sum = 0
    for i in nums:
        if i%2==0:
            sum+=i
    return sum

nums = [2,3,4,6,8,7]
print(sum_even(nums))
'''




#  What does [n * n for n in range(4)] produce?
''' Output = [0,1,4,9] '''




# What error does print(Hello) raise, and why?
''' Output = Nameerror as Hello variable is not defined '''




# Write grade(score) : 90+ is A, 75+ is B, otherwise C.

'''def grade(score):
    if(score>90):
        return "A"
    elif(score>75 and score<90):
        return "B"
    else:
        return "C"

print(grade(45))'''




#Print the largest number in [3, 1, 4, 1, 5] without max() .

'''def Largest(list):
    max = float("-inf")
    for num in list:
        if(max<num):
            max = num
    return max

print(Largest([3, 1, 4, 1, 5]))'''