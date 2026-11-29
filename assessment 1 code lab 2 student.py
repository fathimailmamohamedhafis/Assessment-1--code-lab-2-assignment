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

        for i in range (1, totalstudents+1 ):
            if i >=len(lines):
                break#loop through rest of the lines

            line = lines[i].strip()
            if line== "":
                continue

            parts= line.split(",")

            #unpack the comma seperated values
            studentid = parts[0].strip()
            studentname = parts[1].strip()
            cw1=int(parts[2].strip())
            cw2=int(parts[3].strip())
            cw3=int(parts[4].strip())
            marks=int(parts[5].strip())

            #calculates total and percentage 
            totalcw = cw1 + cw2+ cw3
            overallscore= totalcw +marks
            overallpct = (overallscore/160)*100
            lettergrade= grade(overallpct)
            #store everything in dictionary 
            record={
                "id": studentid,
                "name": studentname,
                "cw1": cw1, 
                "cw2": cw2,
                "cw3": cw3, 
                "totalcw": totalcw,
                "exam": marks,
                "totalscore": overallscore,
                "percentage":overallpct,
                "grade":lettergrade,
            }



