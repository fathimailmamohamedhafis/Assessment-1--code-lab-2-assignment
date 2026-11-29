import tkinter as tk
import os
from tkinter import messagebox

DATAFILE= "c:\Users\farmi\Downloads\studentMarks.txt"#location of the file 
#below is a global list that will hold all stucdent dictionaries
student_list=[]

def grade(percentage):
    #this will make the grade based off of the percentage score
    if percentage>=70:
        return "A"
    elif percentage >= 60:
        return "B" 
    elif percentage >=50:
        return "C"
    elif percentage>=40:
        return"D"
    else:
        return "F"
def studentfile():
    #this will read the studentMarks file and store each student as a dictionary
    global student_list
    student_list[]

    if not os.path.exists(DATAFILE):
        messagebox.showerror(
            "missing file",
            f"Couldn't find {DATAFILE}"
        )
        return
    try:
        with open (DATAFILE,"r")as f:
            lines=f.readlines()
            
        if len(lines)==0:
            messagebox.showwarning ("file is empty..")
            return 

        #this first line will show how many students is in the class
        totalstudents=int(lines[0].strip())