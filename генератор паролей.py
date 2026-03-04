from random import choices

digits = '0123456789'
uppercase = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
lowercase = 'abcdefghijklmnopqrstuvwxyz' 
punctuation = '!#$%&*+-=?@^_' 

chars = ''

pwd_length = int(input('Введите желаемую длину пароля: '))
pwd_auto = (input('Сгенерировать пароль автоматически? (y, n): ') == 'y')

for text, seq in (('Включить цифры',         digits     ),
                  ('Включить uppercase',     uppercase  ),
                  ('Включить lowercase',     lowercase  ),
                  ('Включить спец. символы', punctuation)):
    if pwd_auto or (input(text + ' (y, n): ') == 'y'):
        chars += seq

password = ''.join(choices(chars, k=pwd_length))

print('\n', password, '\n', sep='')