from tkinter import *
from tkinter import messagebox
import random




class tictactoe():
    def __init__(self,window,mode='multiplayer'):
        self.window=window
        self.window.title('tictactoe')
        self.board=['']*9 #or ['','','','','','','','','']
        self.buttons=[]
        self.playermode=mode
        self.currentplayer='x'
        self.creatingbutton()
    def computerrandomchoice(self):
        emptyspots=[i for i,buttontext in enumerate(self.board) if buttontext=='']
        randomspot=random.choice(emptyspots)
        self.makemove(randomspot)

        

    def makemove(self,i):
        if self.board[i]=='':
            self.board[i]=self.currentplayer
            self.buttons[i].config(text=self.currentplayer)
            if self.checkwinner():
                messagebox.showinfo('Game over',self.currentplayer +' has won the game')
                self.resetgame()
            elif '' not in self.board:
                messagebox.showinfo('Game over','Draw')
                self.resetgame()
            else:
                self.currentplayer='o' if self.currentplayer=='x' else 'x'
                if self.playermode=='singleplayer' and self.currentplayer=='o':
                    self.computerrandomchoice()
        
                # if self.currentplayer=='x':
                #     self.currentplayer='o'
                # else:
                #     self.currentplayer='x'
    def resetgame(self):
        self.board=['']*9
        for btn in self.buttons:
            btn.config(text='')
        self.currentplayer='x'
    
    
    def checkwinner(self):
        wincombinations=[
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
        ]
        for i in wincombinations:
            if self.board[i[0]]!='' and self.board[i[0]]==self.board[i[1]]== self.board[i[2]]:
                return True
        return False

    




    def creatingbutton(self):
        for i in range(0,9):
            btn=Button(self.window,width=10,height=5,font='Tahoma',command=lambda i=i: self.makemove(i))
            btn.grid(row=i//3,column=i%3)
            self.buttons.append(btn)
#creating an object


def chosemode():
    def startgame(mode):
        modewindow.destroy()
        root=Tk()
        tictactoe(root,mode)
        root.mainloop()

    modewindow=Tk()
    modewindow.geometry('300x300')
    
    labelwelcome=Label(modewindow,text='welcome',foreground='black',background='red',width=50,height=5)
    labelwelcome.grid(row=0,column=0)

    #buttonsp=Button(modewindow,text='single player',background='red',width=50,height=5,fg='black',command=lambda:startgame('singleplayer'))
    #buttonsp.grid(row=1,column=0)

    #buttonmp=Button(modewindow,text='multiplayer',background='red',width=50,height=5,fg='black',command=lambda:startgame('multiplayer'))
    #buttonmp.grid(row=2,column=0)

    ntrysp=Entry(modewindow,background='red',width=60,fg='black')
    ntrysp.grid(row=1,column=0)
    playermode=ntrysp.get()
    
    btnsp=Button(modewindow,text='confirm',command=lambda:startgame(playermode)).grid(row=1,column=1)

    buttonexit=Button(modewindow,text='exit',background='red',width=50,height=5,command=exit,fg='black')
    buttonexit.grid(row=3,column=0)


    modewindow.mainloop()
if __name__=='__main__':
    chosemode()