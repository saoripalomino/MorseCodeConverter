with open('let_sym.txt', 'r') as file:
  lines= file.readlines()
  let_sym_list=[]
  for line in lines:
    let_sym_list.append(line.strip())

with open('mor_ode.txt', 'r') as file:
  lines1=file.readlines()
  mor_code_list=[]
  for line in lines1:
    mor_code_list.append(line.strip())

message=input("Enter a message: ")
def encode(message):
  message_caps=message.upper()
  message_list=list(message_caps)
  coded_message=[]
  for char in message_list:
    if char in let_sym_list:
      index=let_sym_list.index(char)
      coded_message.append(mor_code_list[index])
  print(coded_message)

encode(message)