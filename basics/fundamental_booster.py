print("Welcome to the Interactive Personal Data Collector!")


name=input('Enter Name:')
age=int(input('Enter Age:'))
height=float(input('Enter Height:'))
fav_no=int(input('Enter Favorite Number:'))

print("Thank you! Here is the information we collected:")
print(f'Name:{name} (Type:{type(name)} , Memory Address:{id(name)})')
print(f'Age:{age} (Type:{type(age)} , Memory Address:{id(age)})')
print(f'Height:{height} (Type:{type(height)} , Memory Address:{id(height)})')
print(f'Favorite Number:{fav_no} (Type:{type(fav_no)} , Memory Address:{id(fav_no)})')

age_count=2026-age;
print(f'Your Birth Year is Approximately :{age_count} (based on your age of {age}) ')
print("Thank you for using your personal Data Collector. Good Bye!")