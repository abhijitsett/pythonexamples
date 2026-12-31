
nums=[1,2,3,4,5]
my_dict={}

for num in nums:
    my_dict[num]=num**2
print(my_dict)

print({num:num**2 for num in nums})

my_dict2={}
for num in nums:
    if num%2 == 0:
        my_dict2[num]=num**2
print(my_dict2)

print({num:num**2 for num in nums if num%2 == 0})