print("Finding odd numbers")
end = int(input("Enter end range"))
nums = range(1, end)

odd=[x for x in nums if x%2!=0]
print(odd)


print("Capitalizing the first alphabet")
fruits=['apple','strawberry','mango','watermelon']
capitalized_list = [word.capitalize() for word in fruits]

print(capitalized_list)




