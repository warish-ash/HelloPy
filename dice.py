import random 
from tkinter import * 

root = Tk()
root.title('Dice Roller')


result = Label(root, text = 'Roll the dice!')
result.pack(pady=10)


def roll_dice():
    dice1 = random.randint(1,6)
    dice2 = random.randint(1,6)
    result.config(text = f'Dice: {dice1}\n\nDice:{dice2}')


roll_button = Button(root, text = 'Roll Dice', command=roll_dice)
roll_button.pack()    
    

root.mainloop()






#for i in range(2):
  #   dice = random.randrange(1, 7)

  #   print('Dice :',dice)
