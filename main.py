print('''
  Login as:
  1. Alice
  2. Bob
''')

auth = int(input("Choice: "))

print('''
  1. Send message
  2. View messages
  3. Logout
''')

action = int(input("Choose: "))

if action == 1:
  text = input("Message: ")
  
  message = {
    "Alice": {
      "Bob": [
        # empty list to append new messages
      ]
    },
    "Bob": {
      "Alice": [
        
      ]
    }
  }
  
  message["Alice"]["Bob"].append(text)
  print(message)
  
elif action == 2:
  pass
  
elif action == 3:
  pass