x = float(input('qual o valor da casa? '))
y = float(input('qual seu salario? '))
z = float(input('quantos anos vc pretende pagar? '))
if x/(z*12) <= y*0.3:
  print('aprovado, suas prestações mensais serão de {:.2f}'.format(x/(z*12)))
else: print('negado, suas prestações mensais seriam de {:.2f}, oque é alto de mais'.format(x/(z*12)))
