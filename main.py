memes = {
    'Треш':'Что-то абсурдное',
    'Бро':'Друг',
    'Btw':'By the way (кстати)'
}
while True:
    word = input().capitalize()
    if word in memes:
        print(memes[word])
    else:
        print('Error!')

    if input('Выйти?').capitalize() == 'Да':
        break
    else:
        continue
