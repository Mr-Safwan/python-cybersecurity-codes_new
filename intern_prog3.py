#generate a secure password every time the program is run
import secrets
import string

char=string.ascii_letters + string.digits + "@#$%^&*"
password=''.join(secrets.choice(char) for _ in range(20))

print("Generated password:",password)

