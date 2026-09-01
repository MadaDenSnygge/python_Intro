# import math
# def functions(x):
#     if x - math.floor(x) < 0.5:
#         return math.floor(x)
#     else:
#         return math.ceil(x)
# functions(2.9)
# print(functions(2.4))

# def main():
#   tries = input("Number of tries? ")
#   conversions = input("Number of conversions? ")
#   if int(tries) < int(conversions):
#     print("Impossible: too many conversions or too few tries.")
 
#   penalties = input("Number of penalties? ")
#   drop_goals = input("Number of drop goals? ")
#   result = int(tries)*5 + int(conversions)*2 + int(penalties)*3 + int(drop_goals)*3
#   print(f'Game points: {result}')
# pass
# main()

# import math
# def shell_volume(r, R):
#   volume = (4/3)* math.pi * (pow(R, 3) - pow(r, 3))
#   return volume

# def main():
#   inner_radius = input('Inner radius (m)? ')
#   outer_radius = input('Outer radius (m)? ')
#   density = input('Density (kg/m^3)? ')

#   volume = shell_volume(float(inner_radius), float(outer_radius))
#   mass = volume *int(density)
  
#   print(volume)
#   print(mass)
#   pass


# hello = "helo"
# print(2**7)
# str.c

# def pop_balloons(all_balloons, amount_to_pop):
#   for balloon in range(amount_to_pop):
#     if all_balloons == []:
#       print("No balloons left")
#       exit()
#     balloon = all_balloons.pop()
#     print(f"Popped the {balloon} balloon!")
#     return all_balloons
# pop_balloons([1,2,4,5],3)


# def div9(num):
#   first_sum = 0
#   second_sum = 0
#   for number in str(num):
#     first_sum += int(number)
#   print(first_sum)
#   for number in str(first_sum):
#     second_sum += int(number)
#   print(second_sum)
# div9(1998)

# counts = {"pig": 19, "cat":57, "wolf":42, "horse":26}
# def find_highest_number(counts):
#   list = []
#   for index in counts:
#     list.append(counts[index])
#   list.sort()
#   return list[-1]

# print(find_highest_number(counts))

# def view_setting(dictionary):
#   final_string = "Current User Settings:\n"
#   if not dictionary:
#     return "No settings available."
#   else:
#     for key,value in dictionary.items():
#       new_key = key[0].upper()
#       key = key[1:]
#       key = new_key + key
#       final_string += f"{key}: {value}\n"
#   return final_string
      

# print("snoopp"[0].upper())

# def sum_letters(s):
#     sum = 0
#     s = s.lower()
    
#     for char in s:
#       if char.isalpha():
#         sum += int(ord(char.lower()))-96
#     return sum
# print(sum_letters('abC d'))


# def validate_isbn(isbn, length):
#     if len(isbn) != length:
#         print(f'ISBN-{length} code should be {length} digits long.')
#         return
#     main_digits = isbn[0:length-1]
#     given_check_digit = isbn[-1]
#     main_digits_list = [int(digit) for digit in main_digits]
#     # Calculate the check digit from other digits
#     if length == 10:
#         expected_check_digit = calculate_check_digit_10(main_digits_list)
#     else:
#         expected_check_digit = calculate_check_digit_13(main_digits_list)
#     # Check if the given check digit matches with the calculated check digit
#     print(expected_check_digit, "hej")
#     if given_check_digit == expected_check_digit:
#         print('Valid ISBN Code.')
#     else:
#         print('Invalid ISBN Code.')
# def calculate_check_digit_10(main_digits_list):
#     # Note: You don't have to fully understand the logic in this function.
#     digits_sum = 0
#     # Multiply each of the first 9 digits by its corresponding weight (10 to 2) and sum up the results
#     for index, digit in enumerate(main_digits_list):
#         digits_sum += digit * (10 - index)
#     # Find the remainder of dividing the sum by 11, then subtract it from 11
#     result = 11 - digits_sum % 11
#     # The calculation result can range from 1 to 11.
#     # If the result is 11, use 0.
#     # If the result is 10, use upper case X.
#     # Use the value as it is for other numbers.
#     if result == 11:
#         expected_check_digit = '0'
#     elif result == 10:
#         expected_check_digit = 'X'
#     else:
#         expected_check_digit = str(result)
#     return expected_check_digit
# def calculate_check_digit_13(main_digits_list):
#     # Note: You don't have to fully understand the logic in this function.
#     digits_sum = 0
#     # Multiply each of the first 12 digits by 1 and 3 alternately (starting with 1), and sum up the results
#     for index, digit in enumerate(main_digits_list):
#         if index % 2 == 0:
#             digits_sum += digit * 1
#         else:
#             digits_sum += digit * 3
#     # Find the remainder of dividing the sum by 10, then subtract it from 10
#     result = 10 - digits_sum % 10
#     # The calculation result can range from 1 to 10.
#     # If the result is 10, use 0.
#     # Use the value as it is for other numbers.
#     if result == 10:
#         expected_check_digit = '0'
#     else:
#         expected_check_digit = str(result)
#     return expected_check_digit
# def main():
#     user_input = input('Enter ISBN and length: ')
#     if(',' not in user_input):
#       print("Enter comma-separated values.")
#     values = user_input.split(',')
#     isbn = values[0]
#     for char in isbn:
#       if char.isnumeric():
#         print("Invalid character was found")
#     try:
#       length = int(values[1])
#     except ValueError:
#       print("Length must be a number.") 
#     if length == 10 or length == 13:
#         validate_isbn(isbn, length)
#     else:
#         print('Length should be 10 or 13.')

# main()

# class Planet:
#     def __init__(self,name,planet_type, star):
#         self.name = name
#         self.planet_type=planet_type
#         self.star = star
        
#         self.check_string(self.name)
#         self.check_string(self.planet_type)
#         self.check_string(self.star)
    
#     def check_string(self,z):

#       print(z)
#       if not isinstance(z,str):
#         raise TypeError("name, planet type, and star must be strings")
#       if z == "":
#         raise ValueError("name, planet_type, and star must be non-empty strings")
    
#     def orbit(self):
#         return f"{self.name} is orbiting around {self.star}..."
#     def __str__(self):
#         return f"Planet: {self.name} | Type: {self.planet_type} | Star: {self.star}"

# planet_1 = Planet("jupiter","big","sun")
# planet_2 = Planet("earth","small","sun")
# planet_3 = Planet("mars", "red", "sun")

# print(planet_1)
# print(planet_2)
# print(planet_3)

# print(planet_1.orbit())
# print(planet_2.orbit())
# print(planet_3.orbit())

# string = [1,2,3,4,5]
# string = string[1:]
# print(string)

# def cube_root(r, epsilon):
#     old = 1.0
#     n = 0

#     print(f"Iteration {n} : {old}")

#     while True:
#         new = (1/3)*((2*old) + r/(old**2))

#         if abs(new - old) < epsilon:
#             break
#         n += 1
#         print(f"Iteration {n} : {new}")

#         old = new
    
# cube_root(27, 0.0001)

# def advance(time):
#   hour = time[0]
#   min = time[1]
#   if min >= 50:
#     tuple= (hour+1,min-50)
#   else:
#     tuple = (hour,min +10)
#   return tuple

# print(advance((8,30)))

# def word_index(string):
#   result = {
    
#   }
#   index = 0
#   list = string.split()
#   for word in list:
#     if word in result:
#         result[word].append(index)
#     else:
#         result[word]=[index]
#     index+=1
    
#     return result
# print(word_index('the spider indexes the spider web'))

# def my_range(start,end):
#     i = start
#     while i < end:
#         yield i
#         i += 1
# for i in range(9):
#     print(next(my_range(1,10)))
#     print(next(my_range(1,10)))

# import math
# class Category:

#   def __init__(self, name):
#     self.name = name 
#     self.ledger = [] #instance variable (list)
    

#   def deposit(self, amount, description = None):
#     if description == None:
#       self.ledger.append({'amount':(amount) ,'description': ''})
#     else:
#       self.ledger.append({'amount':(amount) ,'description': description})

#   def withdraw(self, amount, description= None):
#     if self.check_funds(amount)== True:
#       if description == None:
#         self.ledger.append({'amount':-(amount), 'description': ''})
#       else:
#         self.ledger.append({'amount':-(amount), 'description': description})
#       return True
#     else:
#       return False
    
#   def get_balance(self):
#     balance = 0 
#     for items in self.ledger:
#       balance += items['amount']
#     return balance
  
#   def transfer(self, amount, budget_category):
#     if self.check_funds(amount)==True:
#       self.ledger.append({'amount': -(amount),
#       'description': f'Transfer to {budget_category.name}'})
#       budget_category.deposit(amount, description = f'Transfer from {self.name}')
#       return True 
#     else:
#       return False

#   def check_funds(self, amount):
#     return amount <= self.get_balance()
  
#   def __str__(self):
#     number = int((30-len(self.name))/2)
#     string = f"{'*'*number}{self.name}{'*'*number}\n"
#     for item in self.ledger:
#         new_number =  30 - (len(item["description"]) + len(f"{item["amount"]:.2f}"))
#         new_string = f"{item["description"]}{" " * new_number}{item["amount"]:.2f}\n"
#         string += new_string
#     string += f"Total: {self.get_balance():.2f}"
#     return string

# def create_spend_chart(categories):
#     final_string = "Percentage spent by category\n"
#     total_spent = 0
#     spent_dict = {}
#     for category in categories:
#         category_spent = 0
#         for item in category.ledger:
#             if item["amount"] < 0:
#                 category_spent += abs(item["amount"])
#                 total_spent += abs(item["amount"])
#         spent_dict[category.name] = category_spent
        
#     for key,value in spent_dict.items():
#         spent_dict[key] = int(round(value/total_spent,1)*100)
        
#     # for key in spent_dict:
#     #     final_string += f"{key}{'*' * spent_dict[key]}\n"
        
#     for x in range(100, 0,-10):
#         final_string += f"{x}| "
#         for y in spent_dict:
#             if spent_dict[y] >= x:
#                 final_string += "O "
#             else:
#                 final_string += "  "
#         final_string += "\n"
    
#     return final_string
# def main():  
#     food = Category("Food")
#     clothing = Category("Clothing")
#     other = Category("Other")
#     food.deposit(100, "initial")
#     food.withdraw(50,"potato")
    
#     clothing.deposit(100, "initial")
#     clothing.withdraw(40,"shirt")
    
#     other.deposit(100, "initial")
#     other.withdraw(10,"car")
    
#     print(create_spend_chart([food,clothing,other]))
# main()


# class User:
#   def __init__(self, name, password, email):
#     self.name = name
#     self.password = password
#     self.email = email
#   def getName(self): return self.name
#   def getPassword(self): return self.password
#   def sendMessage(self,message): print(message,"sent to",self.email)
  

# class WebLogin:
#   def __init__(self):
#     self.user_list = []
#   def addUser(self,name,password,email):
#     self.user_list.append(User(name,password,email))
#   def login(self,name,password):
#     pass

# wl = WebLogin()
# wl.addUser("adam",123,"adnwja")
# for x in wl.user_list:
#     print(x.name)
# print(wl.user_list[0].password)

# class DiceStats:
#   def __init__(self):
#     self.dice_list = []
#     self.frequency_list = []
#   def addRoll(self,roll):
#     self.dice_list.append(roll)
#   def getFrequencies(self):
#     for x in range(1,7):
#       temp_amount = 0
#       for roll in self.dice_list:
#         if roll == x:
#           temp_amount += 1
#       self.frequency_list.append(temp_amount)
#       print(self.frequency_list)
#     for x in range(5):
#         if not self.frequency_list[x] == 0:
#           self.frequency_list[x] = self.frequency_list[x]/len(self.dice_list)
#     return self.frequency_list

#   def isFair(self,epsilon):
#     self.getFrequencies()
#     for freq in self.frequency_list:
#       if (1/6 + epsilon) > freq:
#         pass

    
  
  
# def main():
#     dc = DiceStats()
#     dc.addRoll(1)
#     dc.addRoll(2)
#     dc.addRoll(4)
#     dc.addRoll(5)
#     dc.addRoll(1)
#     dc.addRoll(1)
    
#     dc.getFrequencies()
# main()

# class Robot:
#   def __init__(self):
#     self.x = 0
#     self.y = 0
#     self.direction = 'NORTH'
  

#   def turnLeft(self):
#     if self.direction == 'NORTH':self.direction = 'WEST'
#     if self.direction == 'WEST':self.direction = 'SOUTH'
#     if self.direction == 'SOUTH':self.direction = 'EAST'
#     if self.direction == 'EAST':self.direction = 'NORTH'
#   def turnRight(self):
#     if self.direction == 'NORTH':
#         self.direction = 'EAST'
#         return
#     if self.direction == 'EAST':self.direction = 'SOUTH'
#     if self.direction == 'SOUTH':self.direction = 'WEST'
#     if self.direction == 'WEST':self.direction = 'NORTH'
#   def forward(self,n):
#     if self.direction == 'NORTH': self.y += n
#     if self.direction == 'EAST': self.x += n
#     if self.direction == 'SOUTH': self.y -= n
#     if self.direction == 'WEST': self.x -= n
    
#   def getPosition(self):
#         return (self.x,self.y)
#   def getDirection(self):
#         return self.direction

# rb = Robot()
# rb.turnRight()
# print(rb.getDirection())

#import random
#import math
# library = {0:0,
#            1:0,
#            2:0,
#            3:0}
# for x in range(1000):
#     library[math.floor(random.random()*4)] += 1
# print(library)

# self.board = [[1,2,3,4],
#                   [5,6,7,8],
#                   [9,10,11,12],
#                   [13,14,15,0]]

# class EloPool:
#   def __init__(self):
#     self.active_players = {}
#     self.retired_players = []
#   def register_player(self,player):
#     for key in self.active_players:
#       if key == player:
#         print("Player already registered")
#         return
#     self.active_players[player] = 1000
    
#   def match_players(self,player1,player2,result):
#     self.active_players["nina"] = 1100
#     e = 1/(1+10**((self.active_players[player2]-self.active_players[player1])/400))
#     self.active_players[player1] += 40*(result - e)
#     self.active_players[player2] += 40*(e-result)
    
#   def retire_player(self,player):
#     elo = self.active_players[player]
#     self.retired_players[player] = elo
#     elo -= 1000
#     self.active_players.pop(player)
#     elo = elo / len(self.active_players)
#     for x in self.active_players:
#       self.active_players[x] += elo
#   def get_current_players(self):
#     temp_list = []
#     for key,value in self.active_players.items():
#       temp_list.append((key,value))
#     temp_list.sort()
#     print(temp_list)
#   def get_retired_players(self):

#   def get_all_players(self):

# elo = EloPool()
# elo.register_player("nina")
# elo.register_player("philip")
# elo.register_player("adam")
# print(elo.active_players)
# elo.match_players("nina","philip",0)
# print(elo.active_players)
# elo.get_current_players()


# list1 = [1,2,34]
# list2 = [98,6,4,3]
# print(list1+list2)

# team = []
# class Player:
#     def __init__(self):
#       self.offside = False
#       self.x = 0
#       self.team = []

#     def move(self, dx):
#       if self.offside == True and dx > 0:
#         print("Foul")
#         return
      
#       self.x += dx
#       for player in self.team:
#             if player.offside == False:
#               if player.x > self.x:
#                 self.offside = False
        
#     def tackling_or_kick(self):
#       if self.offside == True:
#         print("Foul")
#       else:
#         for player in self.team:
#           if player.x > self.x:
#             player.offside = True

#     def catch_ball(self):
#       if self.offside:
#         print("Foul")

# def initialise_team(n):
#   for i in range(n):
#     team.append(Player())
#   for player in team:
#     player.team = team
#   return team


# initialise_team(2)
# team[0].move(5)
# print(team[0].x)
# team[1].tackling_or_kick
# team[0].move(5)
# print(team[0].x)

def read_strip(filename):
  with open(filename) as f:
    file = f.read().split("\n")
    cords = []
    for line in file:
      cords.append(line.split())
    result = {}
    print(cords)
    for x in range(len(cords)):
      result[cords[x][0]] = cords[x]
      
    return result
print(read_strip("musicstrip.txt"))
        


