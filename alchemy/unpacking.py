list = [1,2,3]
print(list)
print(*list) #unpacked list



def unpack_test(host, port, user):
    print(host, port, user)

config = {
    "host": "localhost",
    "port": 5432,
    "user": "postgres"
}

unpack_test(**config) # arg names have to match the keys in dictionnary 