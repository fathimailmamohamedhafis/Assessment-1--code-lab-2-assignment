from tkinter import*
from pathlib import Path #imports path for clean file path and tkinder to buld the gui
import tkinter as tk

from random import choice, randint



root = tk. Tk()

bgimg= tk.PhotoImage(file = r"c:\Users\farmi\OneDrive\Pictures\Screenshots 1\Screenshot 2026-11-29 052139.png")


root.title("MATH QUIZ")
root. geometry("700x700")
##the size of the window in the output
root.resizable(0,0)
root.grid_rowconfigure(1, weight=1)
root.grid_columnconfigure(0,weight=1)
#fixes size in output window. 
score=IntVar()
#makes a int variable
labelhead= Label(root, text="Ilma's Quiz", font= ('times new roman', 30))
#adds a header and font
labelhead.grid(row=0, column=0)
#importing a photo into the app



homepage= tk.Frame(root)
easypage= tk.Frame(root)
mediumpage=tk.Frame(root)
hardpage=tk.Frame(root)
ending=tk.Frame(root)

PAGES={
    "Home":homepage,
    "Easy":easypage,
    "Medium":mediumpage,
    "Hard":hardpage,
    "Ending":ending,
 }
for page in PAGES.values():
   page.bgimage=bgimg
   bglabel = tk.Label(page, image=bgimg)
   bglabel.place(x=0, y=0, relwidth=1, relheight=1)
   bglabel.lower()

num1= 0
num2=0
score=0
maxques=10
questionstart=0
correctanswer=0
currentanswer= False
answered=False
current_level="Easy"


for page in PAGES.values():
    page.grid(row = 1, column= 0, sticky="nsew")

tk.Label(homepage, text= "THE MATH QUIZ ^^", font=("times new roman", 24,"bold")).grid(pady=20)
#button for level
tk.Button(
    homepage, 
    text="Easy level",
    font=("times new roman",12),
command= lambda: showpage("Easy"),
          ).grid(pady=10)
#lambda makes sure the command isnt called right away 
tk.Button(
    homepage, 
    text="Medium level",
    font=("times new roman",12),
    command= lambda: showpage("Medium"),
          ).grid(pady=10)
tk.Button(
    homepage, 
    text="Hard level",
    font=("times new roman",12),
    command= lambda: showpage("Hard"),
          ).grid(pady=10)

#now making ui (user interface) for each levell
quiz={}
for levelname, frame in [
    ("Easy", easypage),
    ("Medium", mediumpage),
    ("Hard", hardpage),
]:
     tk.Label(
        frame, text=f"{levelname} Level", font=("Times new roman", 14,"bold")).grid(pady=(10,5))
     scorelabel= tk.Label(frame, text= "score:0",font= ("Times new roman", 14,"bold"), fg="black")
     scorelabel.grid(pady=5)
     queslabel=tk.Label (frame, text = "", font=("Times new roman", 14, "bold"))
     queslabel.grid(pady=15)
     enter=tk.Entry(frame, font=("Times new roman", 18),justify="center")
     enter.grid(pady=10)
     buttonrow= tk.Frame(frame)
     buttonrow.grid(pady=10)
     #question labels for score and ques and a button
     tk.Button(
        buttonrow,
        text="submit and check answer",
        font=("times new roman", 14),
        command=lambda:numbers(),
        ).grid(row=0,column=0,padx=10)
     #submit button
     tk.Button(
        buttonrow,
        text="Next question",
        font=("times new roman", 14),
        command=lambda:next_question(),
    ).grid(row=0,column=1,padx=10)
#next question button
     resultlabel= tk.Label(frame,text="",font=("times new roman", 14),fg="green")
     resultlabel.grid(pady=10)
     quiz[levelname]={
        "scorelabel":scorelabel,
        "questionlabel":queslabel,
        "enter":enter,
        "resultlabel": resultlabel,
     }

      #making the final ending page
     endingscorelabel=tk.Label(ending,text="",font=("times new roman", 20, "bold"))
     endingscorelabel.grid(pady=30)

     tk.Button(
        ending,
        text="back to home page",
        font=("times new roman", 14),
        command=lambda:showpage("Home"),
     ).grid(pady=10)
    

     
            

          

     def generate(level):
        global num1, num2, score,correctanswer

        operation= choice (["+", "-", "*", "/"])

        if level=="Easy":
            low, high = 10, 50
        elif level == "Medium":
            low, high = 50, 100
        else:
            low, high = 100, 500
            #numbers beterrn 10, 50 for easy and 50, 100 for medium and 100, 500 for hard

        if operation == "+":
            a = randint (low, high)
            b = randint (low, high)
            #randomizes numbers between the low and high numbers
            answer = a+b
            display = f"{a} + {b}= ?"
            #what the display will be
        elif operation == "-":
            a = randint (low, high)
            b = randint (low, high)
            if b > a:
                a,b = b,a 
            #makes sure the answer isnt negative
                
            answer = a - b
            display = f"{a} - {b}= ?"

        elif operation =="*":
            if level=="Easy":
             a= randint(2, 10)
             b=randint(2,9)
             
            elif level == "Medium":
               a= randint(10,15)
               b= randint (10, 15)
               #makes the number generated random between 10 and btween 15
            else:
               a = randint (10, 50)
               b= randint (10,50)

            answer= a * b
            display = f"{a} * {b} =?"
               
        
          
        else: #division
           if level== "Easy" : 
              divisor = randint (2, 9) # picking the divisor and quotient first causee itll multiply to get the exact divident
              quotient = randint (2, 10)
           elif level == "Medium":
              divisor = randint (5, 15)
              quotient = randint (5, 15)
           else :#division
              divisor = randint (10, 30)
              quotient = randint (10, 30)
              divident = divisor * quotient 
              a, b = divident, divisor
              answer = quotient 
           #puts large number first and smaller number 2nd
              display = f"{divident} / {divisor}=?"
        num1 = a 
        num2= b
        correctanswer= answer
        return a, b , operation, answer, display 
     def showpage(level):
       global score, questionstart,current_level, currentanswer, answered
       
       if level not in PAGES:
          return
       current_level= level
       currentanswer=False
       answered=False
       questionstart=0

       if level in ("Easy", "Medium", "Hard"):
          score= 0
          ui=quiz[level]
          ui["scorelabel"].config(text="score:0", fg="black")
          ui["resultlabel"].config(text="", fg="green")
          ui["enter"].config(state="normal")
          #labels for score, result and enter
          PAGES[level].tkraise()
          next_question()
          return
          
       elif level== "ending":
          endingscorelabel.config(text=f"final score:{score}")
        #makes sure if the quiz ended to displa the score 
       PAGES[level].tkraise()
     

     def next_question(): #below the global variable tracks the quiz's progress and answers across the apps progress
       global questionstart, currentanswer,answered,current_level
       
       if current_level not in quiz:
          return
       #stopping the quiz early if the current level is missing or invalid inside the dictionary of the quiz
       questionstart+=1
       if questionstart>maxques:
          endingscorelabel.config(text=f"Quiz is done! final score is: {score}!")
       #dispalys the ending score and finishes the quiz
         
          showpage("Ending")
          return
       answered = False
       currentanswer= False

       ui = quiz[current_level]#takes ui for the difficulty 
       generated= generate(current_level)


       if not isinstance(generated,(list, tuple))or len (generated)<5: #this makes sure atleast 5 items have been generated before unpacking
          return


       _, _, _, _, display= generated[:5] #displaying text of only the 5th item and ignoring the first 4 values
       #updating questions text and then resetting the box where the user inputs the answer
       ui["questionlabel"].config(text=display)
       ui["enter"].config(state="normal")
       ui["enter"].delete(0, tk.END)
       ui["enter"].focus()
       #status message sgowing and indication of a new question
       ui["resultlabel"].config(
          text=f"questions {questionstart} of {maxques}- has not yet been answered!",
          fg="red",
          #if all questiobns havent been answered this will show

       )

     def numbers ():
       #check if users input matches correctanswer and update the score.
       global score, currentanswer, answered, num1, num2, correctanswer
       if current_level not in quiz:
                return
       ui = quiz[current_level]
      
       if answered or currentanswer:
        ui["resultlabel"].config(text = "already answered", fg= "red")
                #stops user from trying to answer again
        return
       try: 
          youranswer = int (ui["enter"].get().strip())
       except ValueError:
          ui["resultlabel"].config(text=":please enter a number", fg="red")
          return 
       #makes an integer out of the text that was inputed- shows thatt its an error if the text isnt a number

       answered = True
       currentanswer= True

       ui["enter"].config(state="disabled")


       #makes questions that r already answered disabled
      
       if youranswer == correctanswer:
        score += 1
        #increses the score if the users answer is correct
        ui["scorelabel"].config(text=f"score:{score}",fg="green")
        ui["resultlabel"].config(
           text=f"Correct!"
        )
       else:
          ui["resultlabel"]. config(
           text = f"oh, its wrong...., the correct answer is {correctanswer}", fg= "red"
           )


       

    

showpage("Home")
root.mainloop()




