# num_list= []
# # for i in range(1,21):
# #     num_list.append(i**2)
# # print(num_list)
# num_list= [i**2 for i in range(1,21)]
# print(num_list)
num_list= [1,2,3,4,5,6,7,8,9]
num_list1= [i**2 for i in num_list if i%2==0]
print(num_list1)



