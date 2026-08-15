def roles_checker(name):
    if name in user_roles:
        print(f'Welcome {user_roles[name]} {name}')
    else:
        print(f'Sorry,name: {name} does not exist')

user_roles = {
    "Ahmed":'administrator',
    "Salah" : 'analyst',
    "Mohammed" : 'guest'}

user_input = input("Enter a user name: ").strip().capitalize()
roles_checker(user_input)


