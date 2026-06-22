


# s = input("Enter a string: ")

# if s == s[::-1]:
#     print("Palindrome")
# else:
#     print("Not a palindrome")






# s = input("Enter a string: ")

# left = 0
# right = len(s) - 1

# while left < right:
#     if not s[left].isalnum():
#         left += 1
#     elif not s[right].isalnum():
#         right -= 1
#     elif s[left].lower() != s[right].lower():
#         print("Not a palindrome")
#         break
#     else:
#         left += 1
#         right -= 1
# else:
#     print("Palindrome")



# #A list without equal neighbors
# class Solution(object):
#     def countHillValley(self, nums):
#         l = [nums[0]]

#         # Remove consecutive duplicates
#         for i in range(1, len(nums)):
#             if nums[i] != nums[i - 1]:
#                 l.append(nums[i])

#         count = 0

#         # Count hills and valleys
#         for i in range(1, len(l) - 1):
#             if l[i] > l[i - 1] and l[i] > l[i + 1]:
#                 count += 1
#             elif l[i] < l[i - 1] and l[i] < l[i + 1]:
#                 count += 1

#         return count


# # --------- Driver Code ---------
# nums = [2, 4, 1, 1, 6, 5]

# obj = Solution()
# result = obj.countHillValley(nums)

# print("Number of hills and valleys:", result)




# nums = [1, 2, 2, 3, 4, 4, 5]
# print(list(set(nums)))


# #







# even=0
# odd=0
# for i in range(len(nums)):
#     if i%2==0:
#         even.append(nums[i])

#     else:
#         odd.append(nums[i])

#          even=[]
#         odd=[]
#         for i in range(len(nums)):
#             if i%2==0:
#                 even.append(nums[i])
#             else:
#                 odd.append(nums[i])
#         even.sort()
#         odd.sort(reverse=true)

#         e=0
#         o=0
#         for i in range(len(nums)):
#             if i%2==0:
#                 nums[i]=even[i]
#                 e+=0
#             else:
#                 nums[i]=odd[i]
#                 o+=1
#         return .

# Today I realized:
# LeetCode problems don’t want simulation.
# They want the final idea behind the operation.


# TODAY I REALIZED :
# LEETCODE PROBLEMS DON'T WANT SIMULATION .
# THEY WANT THE FINAL IDEA BEHING THE OPERATION 
