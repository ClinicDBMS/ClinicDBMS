import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from tkcalendar import DateEntry
from PIL import Image, ImageTk
import mysql.connector

def open_patient_form():
    def add_patient():
        n = firstname.get()+' '+lastname.get()
        a = age.get()
        g = gender.get()
        p = phone.get()
        ad = address.get()
        if n == "" or a == "" or g == "Select your gender" or p == "" or ad == "":
            messagebox.showwarning("Input Error", "Please fill all required fields.")
            return
        try:
            con = mysql.connector.connect(host='localhost',user='root',password='NishS10305',database='clinic_db')
            cur = con.cursor()
            query = "insert into patients(name, age, gender, phone, address) values (%s, %s, %s, %s, %s)"
            cur.execute(query, (n, int(a), g, p, ad))
            con.commit()
            con.close()
            messagebox.showinfo("Success", "✅ Patient added successfully!")
            root.destroy()  
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    root=tk.Tk()
    root.geometry('750x700')
    root.title('Add New Patient')
    root.configure(bg="#D6E3FF")
    root.resizable(False,False)
    title=tk.Label(root, text='New Patient Registration', font=('Arial',20,'bold'), bg="#D6E3FF", fg="#003351")
    title.pack(padx=10, pady=20)
    a=tk.Label(root, text='Personal Information',font=('Arial',18,'bold'), anchor='w', bg="#D6E3FF", fg="#003351")
    a.pack(fill='x',padx=30,pady=(0,20))
    b=tk.Label(root,text='Name',font=('Arial',16),anchor='w', bg="#D6E3FF", fg="#003351")
    b.pack(fill='x',padx=30,pady=(0,10))
    frame=tk.Frame(root,bg="#D6E3FF")
    frame.pack(padx=30)
    firstname=tk.Entry(frame,font=('Arial',14),width=30, fg="#333333")
    firstname.grid(row=0,column=0)
    lastname=tk.Entry(frame,font=('Arial',14),width=30, fg="#333333")
    lastname.grid(row=0,column=1,padx=20)
    fn=tk.Label(frame,text='First Name',anchor='w',font=8, bg="#D6E3FF", fg="#003351")
    fn.grid(row=1, column=0,sticky='w')
    ln=tk.Label(frame,text='Last Name',anchor='w',font=8, bg="#D6E3FF", fg="#003351")
    ln.grid(row=1, column=1,sticky='w',padx=20)
    ag=tk.Label(frame, text='Age', font=('Arial', 16), anchor='w', bg="#D6E3FF", fg="#003351")
    ag.grid(row=2,column=0,sticky='w',pady=(20,10))
    age=tk.Entry(frame,font=('Arial',14), width=30, fg="#333333")
    age.grid(row=3,column=0,sticky='w')
    g=tk.Label(frame, text='Gender', font=('Arial', 16), anchor='w', bg="#D6E3FF", fg="#003351")
    g.grid(row=4,column=0,sticky='w',pady=(20,10))
    gender=ttk.Combobox(frame, values=["Select your gender","Male","Female","Other"], font=14)
    gender.current([0])
    gender.grid(row=5,column=0,sticky='w')
    pn=tk.Label(frame, text='Phone Number', font=('Arial', 16), anchor='w', bg="#D6E3FF", fg="#003351")
    pn.grid(row=6,column=0,sticky='w',pady=(20,10))
    phone=tk.Entry(frame,font=('Arial',14), width=30, fg="#333333")
    phone.grid(row=7,column=0,sticky='w')
    ad=tk.Label(frame, text='Address', font=('Arial', 16), anchor='w', bg="#D6E3FF", fg="#003351")
    ad.grid(row=8,column=0,sticky='w',pady=(20,10))
    address=tk.Entry(frame,font=('Arial',14), width=30, fg="#333333")
    address.grid(row=9,column=0,sticky='w')
    submit=tk.Button(root,text='Add Patient', bg="#00816D", fg='white', font=('Arial',16,'bold'),command=add_patient, activebackground='#8EE4AF', activeforeground='white')
    submit.pack(pady=30)

    root.mainloop()

def open_doctor_form():
    def submit_doctor():
        name = firstname.get() + " " + lastname.get()
        spec = specialty.get()
        ph = phone.get()
        selected_days = [availabledays.get(i) for i in availabledays.curselection()]
        days_string = ", ".join(selected_days)
        if name == "" or spec == "Select your specialty" or ph == "" or not selected_days:
            messagebox.showwarning("Input Error", "Please fill all required fields.")
            return
        try:
            con = mysql.connector.connect(host='localhost',user='root',password='NishS10305',database='clinic_db')
            cur = con.cursor()
            query = "insert into doctors(name, specialty, availabledays, phone) values (%s, %s, %s, %s)"
            cur.execute(query, (name, spec, days_string, ph))
            con.commit()
            con.close()
            messagebox.showinfo("Success", "✅ Doctor added successfully!")
            root.destroy()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    root=tk.Toplevel()
    root.geometry('750x700')
    root.title('Add New Doctor')
    root.configure(bg="#D6E3FF")
    root.resizable(False,False)
    title=tk.Label(root, text='New Doctor Enrollment', font=('Arial',20,'bold'), bg="#D6E3FF", fg="#003351")
    title.pack(padx=10, pady=20)
    a=tk.Label(root, text='Personal Information',font=('Arial',18,'bold'), anchor='w', bg="#D6E3FF", fg="#003351")
    a.pack(fill='x',padx=30,pady=(0,20))
    b=tk.Label(root,text='Name',font=('Arial',16),anchor='w', bg="#D6E3FF", fg="#003351")
    b.pack(fill='x',padx=30,pady=(0,10))
    frame=tk.Frame(root, bg="#D6E3FF")
    frame.pack(padx=30)
    firstname=tk.Entry(frame,font=('Arial',14),width=30, fg="#333333")
    firstname.grid(row=0,column=0)
    lastname=tk.Entry(frame,font=('Arial',14),width=30, fg="#333333")
    lastname.grid(row=0,column=1,padx=20)
    fn=tk.Label(frame,text='First Name',anchor='w',font=8, bg="#D6E3FF", fg="#003351")
    fn.grid(row=1, column=0,sticky='w')
    ln=tk.Label(frame,text='Last Name',anchor='w',font=8, bg="#D6E3FF", fg="#003351")
    ln.grid(row=1, column=1,sticky='w',padx=20)
    sp=tk.Label(frame, text='Specialty', font=('Arial', 16), anchor='w', bg="#D6E3FF", fg="#003351")
    sp.grid(row=2,column=0,sticky='w',pady=(20,10))
    specialties = [
    "Select Specialty",
    "General Physician",
    "Pediatrician",
    "Cardiologist",
    "Dermatologist",
    "Orthopedic Surgeon",
    "Neurologist",
    "Psychiatrist",
    "Gynecologist",
    "Ophthalmologist",
    "ENT Specialist",
    "Dentist",
    "Oncologist",
    "Urologist",
    "Gastroenterologist",
    "Endocrinologist",
    "Pulmonologist",
    "Nephrologist",
    "Radiologist",
    "Surgeon",
    "Physiotherapist"
]
    specialty=ttk.Combobox(frame, values=specialties,font=14)
    specialty.current([0])
    specialty.grid(row=3,column=0,sticky='w')
    pn=tk.Label(frame, text='Phone Number', font=('Arial', 16), anchor='w', bg="#D6E3FF", fg="#003351")
    pn.grid(row=4,column=0,sticky='w',pady=(20,10))
    phone=tk.Entry(frame,font=('Arial',14), width=30, fg="#333333")
    phone.grid(row=5,column=0,sticky='w')
    ad=tk.Label(frame, text='Available Days', font=('Arial', 16), anchor='w', bg="#D6E3FF", fg="#003351")
    ad.grid(row=6,column=0,sticky='w',pady=(20,10))
    availabledays = tk.Listbox(frame, selectmode = "multiple",font=('Arial', 14),height=6, fg="#333333")
    availabledays.grid(row=7,column=0,sticky='w')
    options = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]
    for element in options:
        availabledays.insert(tk.END,element)       
    submit=tk.Button(root,text='Add Doctor', bg="#00816D", fg='white', font=('Arial',16,'bold'),command=submit_doctor, activebackground='#8EE4AF', activeforeground='white')
    submit.pack(pady=10)

    root.mainloop()
    
def open_appointment_form():
    con = mysql.connector.connect(host='localhost',user='root',password='NishS10305',database='clinic_db')
    curp = con.cursor()
    curp.execute('select name from patients')
    patients=['Select patient name']
    for i in curp.fetchall():
        patients.append(i[0])
    curd = con.cursor()
    curd.execute('select name from doctors')
    doctors=['Select doctor name']
    for j in curd.fetchall():
        doctors.append(j[0])
    available_label=None
    def available_days():
        nonlocal available_label
        if available_label is not None:
            available_label.destroy()
        c=con.cursor()
        c.execute('select availabledays from doctors where name = %s',(dn.get(),))
        days=[]
        for k in c.fetchall():
            days.append(k[0])
        available_label = tk.Label(frame, text=",".join(days), font=('Arial', 12), anchor="w", justify='left')
        available_label.grid(row=5, column=0, columnspan=2, sticky='w', pady=(0, 20))
    def add_apointment():
        date = apptdate.get()
        timeslot = slot.get()
        if pn.get() == "Select patient name" or dn.get() == "Select doctor name" or slot.get() == "Select time slot":
            messagebox.showwarning("Input Error", "Please fill all required fields.")
            return
        try:
            con = mysql.connector.connect(host='localhost',user='root',password='NishS10305',database='clinic_db')
            cur = con.cursor()
            cur.execute("select pid from patients where name = %s", (pn.get(),))
            pid=cur.fetchone()[0]
            cur.execute("select did, availabledays from doctors where name = %s", (dn.get(),))
            did=cur.fetchone()[0]
            check_query = "select * from appointments where did=%s and apptdate=%s and timeslot=%s"
            cur.execute(check_query, (did, date, timeslot))
            if cur.fetchone():
                messagebox.showwarning("Booking Error", "❌ This time slot is already booked for the doctor.")
                return            
            query = "insert into appointments(pid,did,apptdate,timeslot,status) values (%s, %s, %s, %s,'Scheduled')"
            cur.execute(query, (pid,did,date,timeslot))
            con.commit()
            con.close()
            messagebox.showinfo("Success", "✅ Appointment added successfully!")
            root.destroy() 
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    root=tk.Toplevel()
    root.geometry('700x700')
    root.title('Schedule Appointments')
    root.configure(bg="#D6E3FF")
    root.resizable(False,False)
    title=tk.Label(root, text='Schedule a New Appointment', font=('Arial',20,'bold'), bg="#D6E3FF", fg="#003351")
    title.pack(padx=10, pady=20)
    frame=tk.Frame(root,bg="#D6E3FF")
    frame.pack(padx=30, anchor='w')
    p=tk.Label(frame, text='Patient Name', font=('Arial', 16), anchor='w', bg="#D6E3FF", fg="#003351")
    p.grid(row=1,column=0,pady=(20,10),sticky='w')
    pn=ttk.Combobox(frame, values=patients, font=14)
    pn.current([0])
    pn.grid(row=2,column=0,sticky='w')
    d=tk.Label(frame, text='Doctor Name', font=('Arial', 16), anchor='w', bg="#D6E3FF", fg="#003351")
    d.grid(row=3,column=0,pady=(20,10),sticky='w')
    dn=ttk.Combobox(frame, values=doctors, font=14)
    dn.current([0])
    dn.grid(row=4,column=0,sticky='w', pady=(0,20))
    cs=tk.Button(frame, text='View Available Days',font=('Arial',12,'bold'), command=available_days,anchor='w', bg="#00816D", fg='white', activebackground='#8EE4AF', activeforeground='white')
    cs.grid(row=4, column=1, pady=(0,20))
    ad=tk.Label(frame, text="Appointment Date", font=("Arial", 16), bg="#D6E3FF", fg="#003351")
    ad.grid(row=6, column=0, sticky='w',pady=(0,10))
    apptdate = DateEntry(frame, font=("Arial", 12), width=30, background='darkblue',foreground='white', date_pattern='yyyy-mm-dd')
    apptdate.grid(row=7, column=0, pady=10)
    s=tk.Label(frame, text="Time Slot", font=("Arial", 16), bg="#D6E3FF", fg="#003351")
    s.grid(row=8, column=0, sticky='w',pady=(0,10))
    slot_options = [
        "Select time slot",
        "09:00 AM - 09:30 AM",
        "09:30 AM - 10:00 AM",
        "10:00 AM - 10:30 AM",
        "10:30 AM - 11:00 AM",
        "11:00 AM - 11:30 AM",
        "02:00 PM - 02:30 PM",
        "03:00 PM - 03:30 PM"
    ]
    slot=ttk.Combobox(frame,value=slot_options,font=14)
    slot.current([0])
    slot.grid(row=9,column=0,sticky='w')
    submit=tk.Button(root,text='Add Appointment', bg="#00816D", fg='white', font=('Arial',16,'bold'), command=add_apointment, activebackground='#8EE4AF', activeforeground='white')
    submit.pack(pady=30)

    root.mainloop()

def open_update_status_form():
    con = mysql.connector.connect(host='localhost',user='root',password='NishS10305',database='clinic_db')
    cur=con.cursor()
    cur1=con.cursor()
    cur.execute('select * from appointments')
    result=cur.fetchall()
    appointments=["Select appointment"]
    for i in result:
        apptid,pid,did,apptdate,timeslot,status=i
        cur1.execute('select name from patients where pid=%s',(pid,))
        pname=cur1.fetchone()[0]
        cur1.execute('select name from doctors where did=%s',(did,))
        dname=cur1.fetchone()[0]
        string='ApptID: '+str(apptid)+' Dr. '+dname+' with '+pname+' on '+str(apptdate)+' Status: '+status
        appointments.append(string)
    def update():
        if appt.get() == "Select appointment":
            messagebox.showwarning("Input Error", "Please fill all required fields.")
            return
        try:
            selected_appt=appt.get().split()[1]
            newstatus=status.get()
            cur.execute("update appointments set status=%s where apptid=%s",(newstatus,int(selected_appt)))
            con.commit()
            messagebox.showinfo("Success", "✅ Appointment status updated successfully!")
            root.destroy() 

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    root = tk.Toplevel()
    root.geometry("800x400")
    root.configure(bg="#D6E3FF")
    root.resizable(False,False)
    root.title("Update Appointment Status")
    title=tk.Label(root, text = 'Update Appointment Status', font=('Arial',20,'bold'), bg="#D6E3FF", fg="#003351")
    title.pack(padx=10, pady=20)
    frame=tk.Frame(root, bg="#D6E3FF")
    frame.pack(padx=30, anchor='w')
    a=tk.Label(frame, text='Select Appointment',font=('Arial',18), anchor='w', bg="#D6E3FF", fg="#003351")
    a.grid(row=0,column=0,columnspan=2,sticky='w')
    appt=ttk.Combobox(frame, values=appointments, font=14, width=70)
    appt.current([0])
    appt.grid(row=1,column=0,columnspan=2,sticky='w')
    updatestatus=tk.Label(frame, text='Update Status',font=('Arial',18), anchor='w', bg="#D6E3FF", fg="#003351")
    updatestatus.grid(row=2,column=0,pady=(20,0),sticky='w')
    status=ttk.Combobox(frame, values=["Scheduled", "Completed", "Cancelled"], font=14)
    status.current([0])
    status.grid(row=3,column=0,sticky='w',pady=(0,20))
    submit=tk.Button(root,text='Update', bg="#00816D", fg='white', font=('Arial',16,'bold'),command=update, activebackground='#8EE4AF', activeforeground='white')
    submit.pack(pady=10)

    root.mainloop()

def open_med_record_form():
    con = mysql.connector.connect(host='localhost',user='root',password='NishS10305',database='clinic_db')
    curp = con.cursor()
    curp.execute('select name from patients')
    patients=["Select patient name"]
    for i in curp.fetchall():
        patients.append(i[0])
    curd = con.cursor()
    curd.execute('select name from doctors')
    doctors=["Select doctor name"]
    for j in curd.fetchall():
        doctors.append(j[0])
    followupdate=None
    def followup():
        nonlocal followupdate
        followupdate=follow_update.get()
    def add_record():
        recdate = recorddate.get()
        diagnosis_text = diagnosis.get("1.0", "end-1c").strip()
        medicine_text = medicines.get("1.0", "end-1c").strip()
        if pn.get() == "Select patient name" or dn.get() == "Select doctor name":
            messagebox.showwarning("Input Error", "Please fill all required fields.")
            return
        try:
            con = mysql.connector.connect(host='localhost',user='root',password='NishS10305',database='clinic_db')
            cur = con.cursor()
            cur.execute("select pid from patients where name = %s", (pn.get(),))
            pid=cur.fetchone()[0]
            if followupdate!=None:
                query = "insert into medrecords(pid,date,diagnosis,prescription,followup) values (%s, %s, %s, %s, %s)"
                cur.execute(query, (pid,recdate,diagnosis_text,medicine_text,followupdate))
            else:
                query = "insert into medrecords(pid,date,diagnosis,prescription) values (%s, %s, %s, %s)"
                cur.execute(query, (pid,recdate,diagnosis_text,medicine_text))               
            con.commit()
            messagebox.showinfo("Success", "✅ Medical Record added successfully!")
            root.destroy() 
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    root=tk.Toplevel()
    root.geometry('750x700')
    root.title('Add Medical Record')
    root.configure(bg="#D6E3FF")
    root.resizable(False,False)
    title=tk.Label(root, text='Add Medical Record', font=('Arial',20,'bold'), bg="#D6E3FF", fg="#003351")
    title.pack(padx=10, pady=20)
    frame=tk.Frame(root, bg="#D6E3FF")
    frame.pack(padx=30, anchor='w')
    p=tk.Label(frame, text='Patient Name', font=('Arial', 16), bg="#D6E3FF", fg="#003351")
    p.grid(row=0,column=0,pady=10,sticky='w')
    pn=ttk.Combobox(frame, values=patients, font=14)
    pn.current([0])
    pn.grid(row=1,column=0,sticky='w',pady=(0,20))
    d=tk.Label(frame, text='Doctor Name', font=('Arial', 16), bg="#D6E3FF", fg="#003351")
    d.grid(row=0,column=1,pady=10,sticky='w')
    dn=ttk.Combobox(frame, values=doctors, font=14)
    dn.current([0])
    dn.grid(row=1,column=1,sticky='w',pady=(0,20))
    rd=tk.Label(frame, text="Record Date", font=("Arial", 16), bg="#D6E3FF", fg="#003351")
    rd.grid(row=2, column=0, sticky='w',pady=(0,10))
    recorddate = DateEntry(frame, font=("Arial", 12), width=30, background='darkblue',foreground='white', date_pattern='yyyy-mm-dd')
    recorddate.grid(row=3, column=0, pady=10,padx=(0,20))
    fd=tk.Label(frame, text="Follow-Up Date (optional)", font=("Arial", 16), bg="#D6E3FF", fg="#003351")
    fd.grid(row=2, column=1, sticky='w',pady=(0,10))
    follow_update = DateEntry(frame, font=("Arial", 12), width=30, background='darkblue',foreground='white', date_pattern='yyyy-mm-dd')
    follow_update.grid(row=3, column=1, pady=10)
    f=tk.Button(frame, text='Confirm Selection',font=("Arial", 12, 'bold'), bg="#00816D", fg="white", command=followup, activebackground='#8EE4AF', activeforeground='white')
    f.grid(row=4, column=1, pady=10, sticky='w')
    diag=tk.Label(frame, text="Diagnosis", font=("Arial", 14), bg="#D6E3FF", fg="#003351")
    diag.grid(row=5, column=0, sticky='w', pady=(20, 10))
    diagnosis = tk.Text(frame, height=4, width=40, font=("Arial", 12))
    diagnosis.grid(row=6, column=0, columnspan=2, sticky='w')
    pm=tk.Label(frame, text="Prescribed Medicines", font=("Arial", 14), bg="#D6E3FF", fg="#003351")
    pm.grid(row=7, column=0, sticky='w', pady=(20, 10))
    medicines = tk.Text(frame, height=4, width=40, font=("Arial", 12))
    medicines.grid(row=8, column=0, columnspan=2, sticky='w')
    submit=tk.Button(root, text="Add Record", bg="#00816D", fg="white", font=("Arial", 14), command=add_record, activebackground='#8EE4AF', activeforeground='white')
    submit.pack(pady=30)

    root.mainloop()

root = tk.Tk()
root.title("Clinic Database Management System")
root.configure(bg="#D6E3FF")
root.geometry("700x600")
title_frame = tk.Frame(root, bg="#D6E3FF")
title_frame.pack(pady=20)
image = Image.open("logo.png")
image = image.resize((100, 100))
photo = ImageTk.PhotoImage(image)
image_label = tk.Label(title_frame, image=photo, bg="#D6E3FF", bd=0, highlightthickness=0)
image_label.pack(side=tk.LEFT, padx=10)
tk.Label(title_frame, text="Clinic Database Management System", font=('Arial', 20, 'bold'), bg="#D6E3FF", fg="#003351").pack(side=tk.LEFT)
tk.Button(root, text="🧑 Add Patient", font=('Arial', 14), width=50, command=open_patient_form, bg="#00816D", fg='white', activebackground='#8EE4AF', activeforeground='white').pack(pady=5)
tk.Button(root, text="🩺 Add Doctor", font=('Arial', 14), width=50, command=open_doctor_form, bg='#00816D', fg='white', activebackground='#8EE4AF', activeforeground='white').pack(pady=5)
tk.Button(root, text="📅 Schedule Appointment", font=('Arial', 14), width=50, command=open_appointment_form, bg='#00816D', fg='white', activebackground='#8EE4AF', activeforeground='white').pack(pady=5)
tk.Button(root, text="🛠 Update Appointment Status", font=('Arial', 14), width=50, command=open_update_status_form, bg='#00816D', fg='white', activebackground='#8EE4AF', activeforeground='white').pack(pady=5)
tk.Button(root, text="📋 Add Medical Record", font=('Arial', 14), width=50, command=open_med_record_form, bg='#00816D', fg='white', activebackground='#8EE4AF', activeforeground='white').pack(pady=5)
tk.Label(root, text='By Nishan Feroz, Alanwar Limdiwala and Aarav Ketan Bhatt', bg="#D6E3FF", fg="#003351", font=('Arial', 16, 'bold')).pack(pady=30)

root.mainloop()