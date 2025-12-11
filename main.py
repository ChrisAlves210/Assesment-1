from typing import List, Dict, Optional


def load_users(filename: str) -> List[Dict[str, object]]:
  users: List[Dict[str, object]] = []
  with open(filename, 'r', encoding='utf-8') as file:
    for line in file:
      # skip empty lines
      if not line.strip():
        continue

      parts = line.strip().split(',')
      if len(parts) < 4:
        continue

      username = parts[0].strip()
      password = parts[1].strip()
      full_name = parts[2].strip()
      try:
        balance = float(parts[3].strip())
      except ValueError:
        continue
## could add email and phone number for better security ##
      user = {
        'username': username,
        'password': password,
        'full_name': full_name,
        'balance': balance
      }
      users.append(user)
  return users

## just to login the user ##
def login(users: List[Dict[str, object]], username: str, password: str) -> Optional[Dict[str, object]]:
  for user in users:
    if user['username'] == username and user['password'] == password:
      return user
  return None

## this is the name and balance for the user ##
def format_user(user: Dict[str, object]) -> str:
  return f"Name: {user['full_name']}\nBalance: {user['balance']}"


def main() -> None:
  users = load_users('data.txt')

  username = input("Enter Name: ")
  password = input("Enter password: ")

  user = login(users, username, password)
  if user:
    print(format_user(user))
  else:
    print("User name and password not found")
## Should show the name and balance ##

if __name__ == "__main__":
  main()