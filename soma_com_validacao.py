num1 = input('digite um numero: ')
num2 = input('digite outro numero: ')

try:
	num1_float = float(num1)
	num2_float = float(num2)
	print(f'a soma entre {num1_float} e {num2_float} é: {num1_float + num2_float}')
except:
	print('Digite apenas números')