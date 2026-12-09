#variables cases 

camelCase = 1
PascalCase = 2
snake_case = 3

# datatypes
# float includes fractions as well
num = 1.8
num2 = 4/5

print(type(num))
print(type(num2))

# "" inside ''
str = 'we can use "double inverted comas" inside single ones'
print(str)


# unicode
ch = 'h'
print(ord(ch))
n = '3'
print(ord(n))
sp = '%'
print(ord(sp))
space = ' '
print(ord(space))


# indexing
name = "Arundhati"
print(name[0])
print(name[-1])

# slicing
print(name[3:6:1])
print(name[0:10:2])

greet = "Hello how are you?"
print(greet[6:9:1])
print(greet[14:17:1])
print(greet[:6])