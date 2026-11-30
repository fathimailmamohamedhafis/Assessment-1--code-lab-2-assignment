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
            student_list.append(record)

    except ValueError:
        messagebox.showerror("data error", "problem converting marks to numbers ")
    except Exception as err:
        messagebox.showerror("error",f"soemthing went wrong while loading file")

def formatsinglestu(student):
    #this will format 1 students dictionary into a clean readeble block
    text=""
    text+= f"student name: {student['name']}\n"
    text+= f"student number: {student['id']}\n"
    text+= f"total coursework mark:{student['totalcw']}/60(Marks:{student['cw1']},{student['cw2']},{student['cw3']})\n"
    text+= f"exam mark:{student['exam']}100\n"
    text+= f"overall percentage:{student['percentage']:.1f}%\n"
    text+= f"student grade:{student['grade']}\n"
    text+=  "-" * 52 + "\n"
    return text
def writetoscreen(texttoshow):
    #this will clear main display and writes new text in it

    displaybox.config(state="normal")
    displaybox.delete("1.0", tk.END)
    displaybox.insert(tk.END, texttoshow)
    displaybox.config(state="disabled")


def showstudents():
    #displays all students and class average at bottom

    if len (student_list)== 0:
        writetoscreen("no student records found")
        return
    report = "all student records\n"
    report+="="* 52+ "\n\n"

    sumofpercentage= 0

    for student in student_list:
        report += formatsinglestu(student)
        sumofpercentage += student ["percentage"]

    count = len(student_list)
    classaverage = sumofpercentage/count

    report += "\nCLASS SUMMARY\n"
    report+= "=" * 52 + "\n"
    report+= f"number of students in class :{count}\n"
    report+= f"average percentage mark:  {classaverage:.1f}%\n"

    writetoscreen(report)
    statuslabel.config(text=f"showing all {count} student records")
    
def findindividualstudent():
    #searches for student by name or stu no.
    if len (student_list)==0:
        writetoscreen("no records loaded ")
        return

    rawquery = searchentry.get().strip()
    query = rawquery.lower()

    if query =="": #this asks for input of student name or id
        messagebox.showinfo("input needed")
        return

    matches = []
        #match if the query is equal to the exact id of the student
    for student in student_list
        if query == student ["id"].lower() or query in student ["name"].lower():
           matches.append(student)

    if len (matches)==0:
        writetoscreen(f"no student match'{searchentry.get ().strip()}'.\nTry searching by exact ID")    
        #checks if search matches the student 
        statuslabel.config(text="search returned 0 results")

    else: 
        report = f"search result for '{search_entry.get().strip().upper}\n"
        report += "=" * 52 + "\n\n"
        for match in matches:
            report += formatsinglestu(match)


        writetoscreen(report)
        statuslabel.config(text=f"found{len(matches)} mayching records.")

def highstudent():
    #finds and displays students with highest marks 
    if len (student_list)==0:
        writetoscreen("no records loaded")
        return

    topstudent= student_list[0]

    for student in student_list:
        if student["total_score"]> topstudent["total_score"]:
            topstudent= student 
    report = "student with highest score\n"
    report+= "=" * 52 + "\n\n"
    report += formatsinglestu(topstudent)

    writetoscreen(report)
    statuslabel.config(text=f"showing highest scorer:{topstudent['name']}")

def showloweststudent():
    #finds the student with the lowest total score using linear scan
    if len (student_list)==0:
        writetoscreen("no records loaded")
        return
    loweststudent = student_list[0]

    for student in student_list:
        if student["total_score"]<loweststudent["total_score"]:
            loweststudent= student

    report = "student with lowest score\n"
    report+= "=" * 52 + "\n\n"
    report += formatsinglestu(loweststudent)

    writetoscreen(report)
    statuslabel.config(text=f"showing lowest score: {loweststudent['name']}")


def cleardisplay():
    #clears search input field
    searchentry.delete(0,tk.END)
    writetoscreen("select one menu option from above or student by name or id")


#layout setup
window.tk.TK() #intializing the main application window
window.title
window.geometry("700x700")
window.minsize("500x500")
window.configure(bg="blue")


window.columnconfigure(0, weight=1)
window.columnconfigure(1, weight=1)
window.columnconfigure(2, weight=1)

#row 3 will expand vertically
window.rowconconfigure(3, weight=1)

topmenubar= tk.Menu(window)
window.config(menu=topmenubar)
records_menu=tk.Menu (topmenubar,tearoff=0)
topmenubar.add_cascade
records_menu.add_command(label="1. view all students records", command= showstudents)
records_menu.add_command(label="2. search individual student", command=lambda:search_entry.focus())
records_menu.add_command(label="3.show highest overall score", command= showhigheststudent)
records_menu.add_command(label="4.show lowest overall score", command=showloweststudent)

records_menu.add_separator() #horizonta divider

records_menu.add_command(label= "reload data file", command=load_student_file)
records_menu.add_command(label="exit", command= window.quit)

#header banner
banner_title= tk.label(
    window, 
    text="class marks and student record manager",
    font=("times new roman, 15, "bold?"),
    bg="white",
    fg="black",
    pady=14,
)

banner_title.grid(row=0, column=0, columnspan=4, sticky="ew")
button_config={
    "font":("Times new roman", 15, "bold")
    "bg":"#ffffff"
    "fg":"#1f3a52",
    "activebg": "#1f3a52"
    "activefg": "#ffffff",
    "bd": 1, 
    "relief": "raised "
    "cursor": "hand2"
    "pady":8,

}
#sticky:ew is what stretches each button horizontally
btn_all= tk.Button(window, text=" view all records", command = showstudents, **button_config)
btn_all.grid (row=1, column=0, sticky="ew", padx=(15, 6), pafy= (15,8))

btn_high= tk.Button(window, text=" highest total score", command = showhigheststudent, **button_config)
btn_high.grid (row=1, column=1, sticky="ew", padx=6, pafy= (15,8))

btn_low= tk.Button(window, text=" lowest total score", command = showloweststudent, **button_config)
btn_low.grid (row=1, column=2, sticky="ew", padx=(6, 15), pafy= (15,8))

#search bar row
search_label= tk.Label(
    window, 
    text= "search name or student id:",
     "font":("Times new roman", 15, "bold")
     "bg":"#ffffff"
     "fg":"#1f3a52",
     anchor="w"#this will left align the text inside the label


)

search_label.grid(row=2, column= 0, sticky = "ew", padx=(15,6), pady=(4,12))

search_entry=tk.Entry(window, font=("times new roman. 12), bd=1, relied="solid")
search_entry.grid(row=2, column=1, sticky="ew", padx=6, pady=(4,12))
#this will make the search trigger automatically when pressing enter in the search bar
search_entry.bind("<return>", lambda event: find_individual_student())



