
text = ""
while True:
  line = input()
  if line == "":
    break
  text += line + "\n"

max_number = float('-inf')
for word in text.split():
  if word[0] in "123456789" or word[0] == '-':
    try:
      number = int(word)
      max_number = max(max_number, number)
    except ValueError:
      pass
if max_number == float('-inf'): max_number = 0
print(max_number)