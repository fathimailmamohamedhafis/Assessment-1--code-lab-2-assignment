import tkinter as tk
import os
from tkinter import messagebox

DATAFILE= r"c:\Users\farmi\Downloads\studentMarks.txt"#location of the file 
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
    student_list = []
    display_box: tk.Text
    search_entry:tk.Entry
    status_label: tk.Label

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
            messagebox.showwarning ("warning","file is empty..")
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
    text+= f"exam mark:{student['exam']}/100\n"
    text+= f"overall percentage:{student['percentage']:.1f}%\n"
    text+= f"student grade:{student['grade']}\n"
    text+=  "-" * 52 + "\n"
    return text
def writetoscreen(texttoshow):
    #this will clear main display and writes new text in it

    display_box.config(state="normal")
    display_box.delete("1.0", tk.END)
    display_box.insert(tk.END, texttoshow)
    display_box.config(state="disabled")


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
    status_label.config(text=f"showing all {count} student records")
    
def findindividualstudent():
    #searches for student by name or stu no.
    if len (student_list)==0:
        writetoscreen("no records loaded ")
        return

    rawquery = search_entry.get().strip()
    query = rawquery.lower()

    if query =="": #this asks for input of student name or id
        messagebox.showinfo("input needed", "please enter name or id")
        return

    matches = []
        #match if the query is equal to the exact id of the student
    for student in student_list:
        if query == student ["id"].lower() or query in student ["name"].lower():
           matches.append(student)

    if len (matches)==0:
        writetoscreen(f"no student match'{search_entry.get ().strip()}'.\nTry searching by exact ID")    
        #checks if search matches the student 
        status_label.config(text="search returned 0 results")

    else: 
        report = f"search result for '{search_entry.get().strip().upper()}'\n"
        report += "=" * 52 + "\n\n"
        for match in matches:
            report += formatsinglestu(match)


        writetoscreen(report)
        status_label.config(text=f"found{len(matches)} mayching records.")

def highstudent():
    #finds and displays students with highest marks 
    if len (student_list)==0:
        writetoscreen("no records loaded")
        return

    topstudent= student_list[0]

    for student in student_list:
        if student["totalscore"]> topstudent["totalscore"]:
            topstudent= student 
    report = "student with highest score\n"
    report+= "=" * 52 + "\n\n"
    report += formatsinglestu(topstudent)

    writetoscreen(report)
    status_label.config(text=f"showing highest scorer:{topstudent['name']}")

def showloweststudent():
    #finds the student with the lowest total score using linear scan
    if len (student_list)==0:
        writetoscreen("no records loaded")
        return
    loweststudent = student_list[0]

    for student in student_list:
        if student["totalscore"]<loweststudent["totalscore"]:
            loweststudent= student

    report = "student with lowest score\n"
    report+= "=" * 52 + "\n\n"
    report += formatsinglestu(loweststudent)

    writetoscreen(report)
    status_label.config(text=f"showing lowest score: {loweststudent['name']}")


def cleardisplay():
    #clears search input field
    search_entry.delete(0,tk.END)
    writetoscreen("select one menu option from above or student by name or id")


#layout setup
window=tk.Tk() #intializing the main application window
window.title("student marks manager")
window.geometry("700x700")
window.minsize(500,500)
window.configure(bg="blue")


window.columnconfigure(0, weight=1)
window.columnconfigure(1, weight=1)
window.columnconfigure(2, weight=1)

#row 3 will expand vertically
window.rowconfigure(3, weight=1)

topmenubar= tk.Menu(window)
window.config(menu=topmenubar)
records_menu=tk.Menu (topmenubar,tearoff=0)
topmenubar.add_cascade(label="options", menu=records_menu)
records_menu.add_command(label="1. view all students records", command= showstudents)
records_menu.add_command(label="2. search individual student", command=lambda:search_entry.focus())
records_menu.add_command(label="3.show highest overall score", command= highstudent)
records_menu.add_command(label="4.show lowest overall score", command=showloweststudent)

records_menu.add_separator() #horizonta divider

records_menu.add_command(label= "reload data file", command=studentfile)
records_menu.add_command(label="exit", command= window.quit)

#header banner
banner_title= tk.Label(
    window, 
    text="class marks and student record manager",
    font=("times new roman", 15, "bold"),
    bg="white",
    fg="black",
    pady=14,
)

banner_title.grid(row=0, column=0, columnspan=4, sticky="ew")
button_config={
    "font":("Times new roman", 15, "bold"),
    "bg":"#ffffff",
    "fg":"#1f3a52",
    "activebackground": "#1f3a52",
    "activeforeground": "#ffffff",
    "bd": 1, 
    "relief": "raised",
    "cursor": "hand2",
    "pady":8,

}
#sticky:ew is what stretches each button horizontally
btn_all= tk.Button(window, text=" view all records", command = showstudents, **button_config)
btn_all.grid (row=1, column=0, sticky="ew", padx=(15, 6), pady= (15,8))

btn_high= tk.Button(window, text=" highest total score", command = highstudent, **button_config)
btn_high.grid (row=1, column=1, sticky="ew", padx=6, pady= (15,8))

btn_low= tk.Button(window, text=" lowest total score", command = showloweststudent, **button_config)
btn_low.grid (row=1, column=2, sticky="ew", padx=(6, 15), pady= (15,8))

#search bar row
search_label= tk.Label(
    window, 
    text= "search name or student id:",
    font=("Times new roman", 15, "bold"),
    bg="#ffffff",
    fg="#1f3a52",
    anchor="w",#this will left align the text inside the label
)

search_label.grid(row=2, column= 0, sticky = "ew", padx=(15,6), pady=(4,12))
    

search_entry=tk.Entry(window, font=("times new roman", 12), bd=1, relief="solid")
search_entry.grid(row=2, column=1, sticky="ew", padx=6, pady=(4,12))
#this will make the search trigger automatically when pressing enter in the search bar
search_entry.bind("<Return>", lambda event: findindividualstudent())

action_frame= tk.Frame(window, bg="#eaeff2")
action_frame.grid(row=2, column=2, sticky = "ew", padx=(6,15), pady=(4, 12))
action_frame.columnconfigure(0, weight=2)
action_frame.columnconfigure(1, weight=1)

btn_search=tk.Button(
    action_frame,
    text="find student",
    command=findindividualstudent,
    font=("Times new roman", 15, "bold"),
        bg="black",
        fg="white",
        bd= 0, 
        cursor= "hand2",
        pady=6,
)
btn_search.grid(row=0, column=0, sticky="ew", padx=(0,4))

btn_clear=tk.Button(
    action_frame, 
    text="Clear", 
    command=cleardisplay,
    font=("Times new roman", 10 ),
    bg="#ffffff",
    fg="#1f3a52",   
    bd= 0, 
    cursor= "hand2",
    pady=6,
)
btn_clear.grid(row=0, column=1, sticky="ew", padx=(4,0))

display_box=tk.Text(
    window,
    font=("times new roman", 10),
    bg="#ffffff",
    fg="#1a202c",
    wrap="word",
    padx=15, pady=15, bd=1,
    relief="sunken", 
    state="disabled",
)
display_box.grid(row=3, column=0, columnspan=3,sticky="nsew", padx=(15,0), pady=(0,12))

#linking the scroll bar and text bar toghether 
y_scroll=tk.Scrollbar(window, command=display_box.yview)
y_scroll.grid(row=3, column=3, sticky="ns", padx=(0,12))
display_box.config(yscrollcommand=y_scroll.set)

#bottom status bar
status_label=tk.Label(
    window, 
    text="ready",
    font= ("times new roman", 10),
    bg="green",
    fg="black",
    padx=12,
    pady=5,
    anchor="w",
)
status_label.grid(row=4, column=0, columnspan=4, sticky="ew")


studentfile()

if len(student_list)>0:
    showstudents()

window.mainloop()

