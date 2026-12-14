import time
import datetime
from tkinter import *
from tkinter import ttk
import tkinter.messagebox

# ----- MODERN UI THEME -----
# Centralised palette so the look stays consistent and is easy to tweak.
COLORS = {
    "bg": "#0f172a",          # app background (slate-900)
    "surface": "#1e293b",     # cards / panels (slate-800)
    "surface_alt": "#111c33", # slightly darker panel
    "field": "#f8fafc",       # entry background
    "field_fg": "#0f172a",    # entry text
    "text": "#e2e8f0",        # primary text (slate-200)
    "muted": "#94a3b8",       # secondary text (slate-400)
    "accent": "#6366f1",      # indigo-500
    "accent_hover": "#818cf8",
    "success": "#22c55e",
    "success_hover": "#4ade80",
    "danger": "#ef4444",
    "danger_hover": "#f87171",
    "neutral": "#334155",
    "neutral_hover": "#475569",
}

FONT_FAMILY = "Segoe UI"
F_TITLE = (FONT_FAMILY, 26, "bold")
F_SUBTITLE = (FONT_FAMILY, 11)
F_SECTION = (FONT_FAMILY, 13, "bold")
F_LABEL = (FONT_FAMILY, 11, "bold")
F_ENTRY = (FONT_FAMILY, 12)
F_BUTTON = (FONT_FAMILY, 11, "bold")
F_SLIP = ("Consolas", 11)
F_SLIP_TITLE = ("Consolas", 14, "bold")

# ----- Creating the main parent window using Tk() method -----
root = Tk()
root.title("Employee Payroll Manager")
root.geometry("1200x760")
root.minsize(1000, 640)
root.configure(background=COLORS["bg"])

# ----- VARIABLES (unchanged) -----
Name = StringVar()
Address = StringVar()
HoursWorked = StringVar()
payperhour = StringVar()
Payable = StringVar()
TaxValue = StringVar()
NetPayable = StringVar()
GrossPayable = StringVar()
OverTimeBonus = StringVar()
Employer = StringVar()
EmployeeID = StringVar()
TimeOfOrder = StringVar()
Date = StringVar()

Date.set(time.strftime("%d/%m/%Y"))


# FUNCTION to Reset the system to take new values -----
def reset():
    Name.set("")
    Address.set("")
    HoursWorked.set("")
    payperhour.set("")
    Payable.set("")
    TaxValue.set("")
    NetPayable.set("")
    GrossPayable.set("")
    OverTimeBonus.set("")
    Employer.set("")
    EmployeeID.set("")
    txtpayslip.delete("1.0", END)


# FUNCTION to operate calculations in the system -----
def monthlypay():

    txtpayslip.delete("1.0", END)
    weeklyworkhours = float(HoursWorked.get())
    hourlywage = float(payperhour.get())

    # calculating overtime hours
    # 40 is considered as 8 hours of work per day times 5 where, 5 is the number of working days in the week
    overtimehours = (weeklyworkhours - 40)

    # calculating overtime bonus
    # overtime pay is calculated using 1.5 times the regular pay
    overtimepay = overtimehours * hourlywage * 1.5

    # if overtime hours exist...
    if (overtimehours > 0):
        otbonus = "INR", str('%.2f' % (overtimepay))
        OverTimeBonus.set(otbonus)

        # we have subtracted (overtimehours*hourlywage) to avoid an error which was the adding the bonus 2 times
        grosspay = hourlywage * weeklyworkhours + overtimepay - (overtimehours * hourlywage)
        paymentdue = "INR", str('%.2f' % (grosspay))
        Payable.set(paymentdue)

    # if overtime hours doesnt exist...
    elif (overtimehours <= 0):
        overtime = "INR", str('%.2f' % (overtimepay))
        grosspay = hourlywage * weeklyworkhours
        paymentdue = "INR", str('%.2f' % (grosspay))
        Payable.set(paymentdue)

    # calculating monthly tax here and multiplying by 4 where, 4 is no. of weeks in a months
    # In this case, 0.2 is used because tax is assumed to be 20% which is normally generalised by the govt
    tax = grosspay * 4 * 0.2
    taxed = "INR", str('%.2f' % (tax))
    TaxValue.set(taxed)

    # calculating monthly net pay
    netpay = (grosspay * 4) - tax
    totalnetpay = "INR", str('%.2f' % (netpay))
    NetPayable.set(totalnetpay)


# FUNCTION to Display Payslip in payslip widget -----
def payslipinfo():
    txtpayslip.delete("1.0", END)
    txtpayslip.insert(END, "\t\tPAY SLIP\n\n")
    txtpayslip.insert(END, "Name :\t\t" + Name.get() + "\n\n")
    txtpayslip.insert(END, "Address :\t\t" + Address.get() + "\n\n")
    txtpayslip.insert(END, "Employer :\t\t" + Employer.get() + "\n\n")
    txtpayslip.insert(END, "Employee ID :\t\t" + EmployeeID.get() + "\n\n")
    txtpayslip.insert(END, "Weekly Work Hours :\t\t" + HoursWorked.get() + "\n\n")
    txtpayslip.insert(END, "Hourly Pay :\t" + payperhour.get() + "\n\n")
    txtpayslip.insert(END, "Weekly Gross Pay :\t\t" + Payable.get() + "\n\n")
    txtpayslip.insert(END, "Monthly Tax Paid :\t\t" + TaxValue.get() + "\n\n")
    txtpayslip.insert(END, "Monthly Net Pay :\t\t" + NetPayable.get() + "\n\n")


# FUNCTION to create exit button for the System -----
def exit():
    answer = tkinter.messagebox.askyesno("Employee system", "Do you want to exit the system?")
    if answer > 0:
        root.destroy()
        return


# ----- Small helper to build a flat, modern "pill" button -----
def make_button(parent, text, command, bg, hover_bg, fg="#ffffff"):
    btn = Button(
        parent,
        text=text,
        command=command,
        font=F_BUTTON,
        fg=fg,
        bg=bg,
        activebackground=hover_bg,
        activeforeground=fg,
        relief=FLAT,
        bd=0,
        cursor="hand2",
        padx=18,
        pady=12,
    )
    btn.bind("<Enter>", lambda e: btn.config(bg=hover_bg))
    btn.bind("<Leave>", lambda e: btn.config(bg=bg))
    return btn


# ----- Helper to build a labelled entry inside the form grid -----
def make_field(parent, label_text, variable, row, column):
    cell = Frame(parent, bg=COLORS["surface"])
    cell.grid(row=row, column=column, padx=14, pady=10, sticky="ew")
    lbl = Label(
        cell,
        text=label_text,
        font=F_LABEL,
        fg=COLORS["muted"],
        bg=COLORS["surface"],
        anchor="w",
    )
    lbl.pack(fill=X)
    ent = Entry(
        cell,
        textvariable=variable,
        font=F_ENTRY,
        bd=0,
        relief=FLAT,
        bg=COLORS["field"],
        fg=COLORS["field_fg"],
        insertbackground=COLORS["field_fg"],
        highlightthickness=1,
        highlightbackground=COLORS["neutral"],
        highlightcolor=COLORS["accent"],
        justify="left",
    )
    ent.pack(fill=X, ipady=7, pady=(5, 0))
    return ent


# =================== HEADER ===================
header = Frame(root, bg=COLORS["surface_alt"], height=110)
header.pack(side=TOP, fill=X)
header.pack_propagate(False)

header_inner = Frame(header, bg=COLORS["surface_alt"])
header_inner.pack(fill=BOTH, expand=True, padx=30)

title_box = Frame(header_inner, bg=COLORS["surface_alt"])
title_box.pack(side=LEFT, pady=18)

Label(
    title_box,
    text="Payroll Management System",
    font=F_TITLE,
    fg=COLORS["text"],
    bg=COLORS["surface_alt"],
    anchor="w",
).pack(anchor="w")

Label(
    title_box,
    text="Calculate weekly gross pay, overtime, tax and monthly net pay",
    font=F_SUBTITLE,
    fg=COLORS["muted"],
    bg=COLORS["surface_alt"],
    anchor="w",
).pack(anchor="w")

date_box = Frame(header_inner, bg=COLORS["surface"])
date_box.pack(side=RIGHT, pady=20)
Label(date_box, text="DATE", font=(FONT_FAMILY, 9, "bold"),
      fg=COLORS["muted"], bg=COLORS["surface"]).pack(padx=18, pady=(10, 0))
Label(date_box, textvariable=Date, font=(FONT_FAMILY, 16, "bold"),
      fg=COLORS["accent_hover"], bg=COLORS["surface"]).pack(padx=18, pady=(0, 10))

# =================== BODY ===================
body = Frame(root, bg=COLORS["bg"])
body.pack(side=TOP, fill=BOTH, expand=True, padx=24, pady=24)

# ----- LEFT: form + buttons -----
left = Frame(body, bg=COLORS["bg"])
left.pack(side=LEFT, fill=BOTH, expand=True)

form_card = Frame(left, bg=COLORS["surface"], bd=0, highlightthickness=0)
form_card.pack(side=TOP, fill=BOTH, expand=True)

Label(
    form_card,
    text="Employee & Pay Details",
    font=F_SECTION,
    fg=COLORS["text"],
    bg=COLORS["surface"],
    anchor="w",
).grid(row=0, column=0, columnspan=2, sticky="w", padx=14, pady=(18, 4))

form_card.grid_columnconfigure(0, weight=1, uniform="col")
form_card.grid_columnconfigure(1, weight=1, uniform="col")

# ENTRY WIDGETS (same variables, modern layout) -----
empname = make_field(form_card, "EMPLOYEE NAME", Name, 1, 0)
empaddress = make_field(form_card, "ADDRESS", Address, 1, 1)
empemployer = make_field(form_card, "EMPLOYER", Employer, 2, 0)
empid = make_field(form_card, "EMPLOYEE ID", EmployeeID, 2, 1)
empworkhours = make_field(form_card, "WEEKLY WORK HRS", HoursWorked, 3, 0)
emppayperhour = make_field(form_card, "HOURLY PAY", payperhour, 3, 1)
emptax = make_field(form_card, "MONTHLY TAX", TaxValue, 4, 0)
empovertime = make_field(form_card, "OVERTIME PAY", OverTimeBonus, 4, 1)
empgrosspay = make_field(form_card, "WEEKLY GROSS PAY", Payable, 5, 0)
empnetpay = make_field(form_card, "MONTHLY NET PAY", NetPayable, 5, 1)

# ----- BUTTONS -----
button_bar = Frame(left, bg=COLORS["bg"])
button_bar.pack(side=TOP, fill=X, pady=(20, 0))

salarybutton = make_button(button_bar, "Monthly Salary", monthlypay,
                           COLORS["accent"], COLORS["accent_hover"])
salarybutton.pack(side=LEFT, expand=True, fill=X, padx=(0, 8))

payslipbutton = make_button(button_bar, "Print Payslip", payslipinfo,
                            COLORS["success"], COLORS["success_hover"])
payslipbutton.pack(side=LEFT, expand=True, fill=X, padx=8)

resetbutton = make_button(button_bar, "Reset System", reset,
                          COLORS["neutral"], COLORS["neutral_hover"])
resetbutton.pack(side=LEFT, expand=True, fill=X, padx=8)

exitbutton = make_button(button_bar, "Exit System", exit,
                         COLORS["danger"], COLORS["danger_hover"])
exitbutton.pack(side=LEFT, expand=True, fill=X, padx=(8, 0))

# ----- RIGHT: payslip panel -----
right = Frame(body, bg=COLORS["surface"], width=380)
right.pack(side=RIGHT, fill=Y, padx=(24, 0))
right.pack_propagate(False)

Label(
    right,
    text="PAYSLIP",
    font=F_SECTION,
    fg=COLORS["text"],
    bg=COLORS["surface"],
).pack(pady=(18, 4))

Label(
    right,
    text="Generated with 'Print Payslip'",
    font=(FONT_FAMILY, 9),
    fg=COLORS["muted"],
    bg=COLORS["surface"],
).pack(pady=(0, 12))

slip_wrap = Frame(right, bg=COLORS["field"])
slip_wrap.pack(fill=BOTH, expand=True, padx=18, pady=(0, 18))

txtpayslip = Text(
    slip_wrap,
    height=22,
    width=34,
    bd=0,
    relief=FLAT,
    padx=16,
    pady=16,
    font=F_SLIP,
    fg=COLORS["field_fg"],
    bg=COLORS["field"],
    wrap=WORD,
)
txtpayslip.pack(fill=BOTH, expand=True)

root.mainloop()
