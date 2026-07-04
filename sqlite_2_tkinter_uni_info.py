import json
import os
import tkinter as tk
import tkinter.messagebox
import sqlite3
import re


student={}
Uni_Info = os.path.join(os.path.dirname(__file__), "Uni_Info.json")

conn = sqlite3.connect("uni_info.db")
c = conn.cursor()
c.execute("""
    CREATE TABLE IF NOT EXISTS Information(
        student_number TEXT,
        first_name TEXT,
        last_name TEXT,
        phone_number TEXT,
        student_ID TEXT,
        national_ID TEXT,
        major TEXT        
    )
    """)



def search():
    global c
    search_user = entry_search.get()
    pattern = f"%{search_user}%"
    
    c.execute("""
              SELECT * FROM Information WHERE 
                        first_name LIKE ? OR
                        last_name LIKE ? OR
                        national_ID LIKE ? OR
                        major LIKE ?             
              
              """, (pattern, pattern, pattern, pattern))
    result = c.fetchall()
    if not result:
        tkinter.messagebox.showerror("Not found" , "there is no such person")
        return
    else:
        text.config(state="normal")
        text.delete("1.0", "end")
        for i in result:
            
            student_info = {
                "student_number": i[0],
                "first_name": i[1],
                "last_name": i[2],
                "phone_number": i[3],
                "student_ID": i[4],
                "national_ID": i[5],
                "major": i[6]
            }
            formatted = json.dumps(student_info, indent=4, ensure_ascii=False)
            text.insert("end", formatted + "\n\n")
        text.config(state="disabled")
        
    conn.commit()
def delete_student():
    global c
    
    a = entry_delete_student.get()
    c.execute("DELETE from Information WHERE student_number = ? ",(a,))
    if a in student:
        student.pop(a)
        tkinter.messagebox.showinfo("Success" , "Student has beed deleted")
    else:
        tkinter.messagebox.showerror("Error", "Student not found")
        
    
    conn.commit()
    return student
def show_all():
    global c
    text.config(state="normal")
    text.delete("1.0", "end")

    c.execute("SELECT * FROM Information")
    rows = c.fetchall()

    if not rows:
        text.insert("end", "No student found in database.")
    else:
        for row in rows:
            student_info = {
                "student_number": row[0],
                "first_name": row[1],
                "last_name": row[2],
                "phone_number": row[3],
                "student_ID": row[4],
                "national_ID": row[5],
                "major": row[6]
            }

            formatted = json.dumps(student_info, indent=4, ensure_ascii=False)
            text.insert("end", formatted + "\n\n")

    text.config(state="disabled")
def specific_student():
    
    name_last = entry_first_name_rightframe.get().strip() + entry_last_name_rightframe.get().strip()
    for i,j in student.items():
        if j['first_name']+j['last_name'] == name_last:
            text.config(state="normal")
            text.insert("end" , f"{i} : {j}")
            text.config(state="disabled")
            return
            
    tkinter.messagebox.showerror("Error" , "student not found")
def in_put_sqlite():
    global c
    student_number = entry_student_number.get()
        
    first_name = entry_first_name.get() 
        
    last_name  = entry_last_name.get()

    phone_number = entry_phone_number.get()
        
    student_ID = entry_student_ID.get()
    
    national_ID = entry_national_ID.get()
 
    major = entry_major.get()
    student_list = [student_number, first_name, last_name, phone_number, student_ID, national_ID, major]
    c.execute("INSERT INTO Information (student_number, first_name, last_name, phone_number, student_ID, national_ID, major) VALUES (?, ?, ?, ?, ?, ?, ?)", student_list)
    conn.commit()
def in_put():
    student_number = entry_student_number.get()
        
    first_name = entry_first_name.get()
    if first_name.isdigit():
        tkinter.messagebox.showerror("Error_first_name" , "Invalid input!")
        return
    last_name  = entry_last_name.get()
    if last_name.isdigit():
        tkinter.messagebox.showerror("Error_last_name" , "Invalid input!")
        return
    phone_number = entry_phone_number.get()
    if not re.fullmatch(r"09\d{9}", phone_number):
        tkinter.messagebox.showerror("Error_phone_number" , "Invalid input!")
        return
    student_ID = entry_student_ID.get()
    if not student_ID.isdigit():
        tkinter.messagebox.showerror("Error_student_ID" , "Invalid input!")
        return
    national_ID = entry_national_ID.get()
    if not national_ID.isdigit():
        tkinter.messagebox.showerror("Error_national_ID" , "Invalid input!")
        return
    major = entry_major.get()
    student.update({f'{student_number}' : {'first_name' : f"{first_name}" , 'last_name' : f'{last_name}', 'phone_number' : phone_number , 'student_ID' : student_ID , 'national_ID' : national_ID , "major1" : major}})
    return student    
def load():
    global student
    if os.path.exists(Uni_Info):
        with open(Uni_Info,'r') as file:
            student = json.load(file)
    else:
        tkinter.messagebox.showerror("Error" , "File not found")
def save():
    global student
    with open(Uni_Info , 'w') as file:
        json.dump(student , file , indent = 4) 
def save_all():
    in_put()
    in_put_sqlite()


#region tkinter part
root = tk.Tk()
root.geometry("850x800")
root.minsize(850,800)
root.maxsize(850,800)
root.title("University Student Management System")

menu_bar = tk.Menu(root)
menu_bar= tk.Menu(root)

file_menu= tk.Menu(menu_bar,tearoff=0)
file_menu.add_command(label="load" , command=load)
file_menu.add_command(label="save" , command=save)
file_menu.add_command(label="Exit", command=root.quit)

help_menu= tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="About" , command=lambda: tkinter.messagebox.showinfo("about" , "This is  a tkinter program to help univercity to manage their students information"))
help_menu.add_command(label="how to use" , command=lambda: tkinter.messagebox.showinfo("How to use","you can enter the information on the free space then click the button save to save information \nadd or update student to add or update a exoted student  \ndelete studet to remove a student with his  studentnumber  \nshow all to see all students info   \nsecefic student to find a specifix one with his name "))

menu_bar.add_cascade(label="File", menu=file_menu)
menu_bar.add_cascade(label="Help", menu=help_menu)

root.config(menu=menu_bar)

top_frame = tk.LabelFrame(root)
top_frame.pack(fill="x")

left_frame = tk.LabelFrame(top_frame,text ="add or update student", width=270, height=200)
left_frame.pack(side="left", padx=5, pady=5)
left_frame.grid_propagate(False)
center_frame = tk.LabelFrame(top_frame,text="delete student", width=270, height=200)
center_frame.pack(side="left", padx=5, pady=5)
center_frame.grid_propagate(False)
right_frame = tk.LabelFrame(top_frame,text="specefic_student", width=270, height=200)
right_frame.pack(side="left", padx=5, pady=5)
right_frame.grid_propagate(False)
middle_frame = tk.LabelFrame(root, height=100)
middle_frame.pack(fill="x", padx=5, pady=5)
bottom_frame = tk.LabelFrame(root, text="result", height=200)
bottom_frame.pack(fill="both", expand=True, padx=5, pady=5)

label_student_number= tk.Label(left_frame , text = "student_number").grid(row="0",column=0)
label_first_name= tk.Label(left_frame , text = "first_name").grid(row="1",column=0)
label_last_name= tk.Label(left_frame , text = "last_name").grid(row="2",column=0)
label_phone_number= tk.Label(left_frame , text = "phone_number").grid(row="3",column=0)
label_student_ID= tk.Label(left_frame , text = "student_ID").grid(row="4",column=0)
label_national_ID= tk.Label(left_frame , text = "national_ID").grid(row="5",column=0)
label_major= tk.Label(left_frame , text = "major").grid(row="6",column=0)

entry_student_number= tk.Entry(left_frame)
entry_student_number.grid(row=0 , column=2)
entry_first_name= tk.Entry(left_frame)
entry_first_name.grid(row=1 , column=2)
entry_last_name= tk.Entry(left_frame)
entry_last_name.grid(row=2 , column=2)
entry_phone_number= tk.Entry(left_frame)
entry_phone_number.grid(row=3 , column=2)
entry_student_ID= tk.Entry(left_frame)
entry_student_ID.grid(row=4 , column=2)
entry_national_ID= tk.Entry(left_frame)
entry_national_ID.grid(row=5 , column=2)
entry_major= tk.Entry(left_frame)
entry_major.grid(row=6 , column=2)

button_left_frame = tk.Button(left_frame , text ="save change",command=save_all)
button_left_frame.grid(row=7 , column=2)


label_delete_student= tk.Label(center_frame , text = "student_number").grid(row="0",column=0)

entry_delete_student= tk.Entry(center_frame)
entry_delete_student.grid(row=0 , column=2)

button_center_frame = tk.Button(center_frame , text ="delete",command=delete_student)
button_center_frame.grid(row=2 , column=2)

#right frame 
tk.Label(right_frame , text = "first_name").grid(row="1",column=0)
tk.Label(right_frame , text = "last_name").grid(row="2",column=0)

entry_first_name_rightframe= tk.Entry(right_frame)
entry_first_name_rightframe.grid(row=1 , column=2)
entry_last_name_rightframe= tk.Entry(right_frame)
entry_last_name_rightframe.grid(row=2 , column=2)

button_right_frame = tk.Button(right_frame , text ="find",command=specific_student)
button_right_frame.grid(row=3 , column=2)

#middle_frame
# label_search = tk.Label(middle_frame, text= "Enter").grid(row="0", column="0")
inner= tk.Frame(middle_frame)
inner.pack(fill="x", anchor="w")
entry_search = tk.Entry(inner)
entry_search.grid(row=0,column=0)
button_search = tk.Button(inner, text= "Search", command=search)
button_search.grid(row=0 , column=5 , padx=20)

button_middle_frame = tk.Button(inner , text ="show all details",command=show_all)
button_middle_frame.grid(row=1 , column=0 , columnspan=10,sticky="we")
#bottom_frame
text= tk.Text(bottom_frame)
text.pack(fill="both" , expand=True)
text.insert("end" , student)
text.config(state="disabled")
root.mainloop()
#endregion

