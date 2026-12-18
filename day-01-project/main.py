import random
import string
from wonderwords import RandomWord

rw = RandomWord()

styles = ["letters_numbers", "word_letters", "word_numbers"]
style = random.choice(styles)

if style == "letters_numbers":
  pool = string.ascii_letters + string.digits
  password = "".join(random.choice(pool) for _ in range(10))

elif style == "word_letters":
  word = rw.word().capitalize()
  letters = "".join(random.choice(string.ascii_letters) for _ in range(3))
  password = word + letters

else:
  word = rw.word().capitalize()
  numbers = "".join(random.choice(string.digits) for _ in range(4))
  password = word + numbers

print("Generated Password:", password)