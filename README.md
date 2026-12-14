# Payroll Management System

A desktop **Employee Payroll Manager** built with Python and Tkinter. It calculates an employee's weekly gross pay (including overtime), estimated monthly tax, and monthly net pay from a few inputs, and renders a formatted payslip inside the app.

The interface uses a modern dark "slate" theme: a card-based input form on the left, color-coded action buttons, and a dedicated payslip panel on the right.

---

## Table of contents

- [Features](#features)
- [Screenshot](#screenshot)
- [Requirements](#requirements)
- [Running the project](#running-the-project)
- [Project structure](#project-structure)
- [How it works](#how-it-works)
  - [Application layout](#application-layout)
  - [State variables](#state-variables)
  - [Functions](#functions)
  - [Calculation logic](#calculation-logic)
- [Theming / customization](#theming--customization)
- [Usage walkthrough](#usage-walkthrough)
- [Known behavior & limitations](#known-behavior--limitations)

---

## Features

- Compute **weekly gross pay** with overtime handled at **1.5×** the hourly rate for hours worked beyond 40 per week.
- Estimate **monthly tax** (20% of monthly gross) and **monthly net pay**.
- Generate a formatted **payslip** with employee details and the computed figures.
- **Reset** all fields to start a new calculation.
- **Exit** with a confirmation dialog.
- Modern, responsive dark-themed UI.

## Screenshot

The main window with a sample calculation (45 hrs @ INR 200/hr):

- Weekly Gross Pay: `INR 9500.00`
- Overtime Pay: `INR 1500.00`
- Monthly Tax: `INR 7600.00`
- Monthly Net Pay: `INR 30400.00`

## Requirements

- **Python 3** (3.8+ recommended).
- **Tkinter** — Python's standard GUI toolkit.
  - On **Windows** and **macOS**, Tkinter ships with the official Python installer; no extra steps.
  - On **Linux**, it is often a separate package (see below).
- A **graphical display** (Tkinter opens a window, so it needs a desktop/X server).

There are **no third-party dependencies** — the app uses only the standard library (`tkinter`, `time`, `datetime`), so there is nothing to `pip install`.

## Running the project

From the repository root:

```bash
python3 mp3new.py
```

On Windows:

```bash
python mp3new.py
```

### Installing Tkinter on Linux (if missing)

If you see `ModuleNotFoundError: No module named 'tkinter'`:

```bash
# Debian / Ubuntu
sudo apt-get install -y python3-tk

# Fedora
sudo dnf install python3-tkinter

# Arch
sudo pacman -S tk
```

### Running on a headless machine

Tkinter needs a display. On a server with no monitor/X server, use a virtual framebuffer:

```bash
sudo apt-get install -y xvfb
xvfb-run -a python3 mp3new.py
```

## Project structure

```
Payroll-Management-System/
├── mp3new.py          # The entire application (UI + logic) in one file
├── README.md          # This file
└── 2016972_Ruudra Amola_miniproject3report.docx   # Original mini-project report
```

The app is intentionally a **single self-contained script**, `mp3new.py`. It has no package layout, config files, or external assets.

## How it works

`mp3new.py` is a classic Tkinter script: it builds the widget tree at module load, wires button clicks to functions, and then hands control to `root.mainloop()`, which keeps the window responsive until the user exits.

### Application layout

The UI is organized into nested frames:

- **`root`** — the main `Tk()` window (`Employee Payroll Manager`).
- **Header** (`header`) — the app title, a subtitle, and a date badge showing today's date.
- **Body** (`body`) — split into two columns:
  - **Left** (`left`):
    - **`form_card`** — a two-column grid of labelled input fields (employee details and computed values).
    - **`button_bar`** — the four action buttons.
  - **Right** (`right`):
    - **`txtpayslip`** — a `Text` widget where the generated payslip is displayed.

Two small helpers remove repetition:

- `make_field(parent, label_text, variable, row, column)` builds a labelled, flat-styled entry bound to a `StringVar`.
- `make_button(parent, text, command, bg, hover_bg, fg)` builds a flat "pill" button with hover color feedback.

### State variables

All input and output values are Tkinter `StringVar`s, so the entries and the underlying data stay in sync automatically:

| Variable        | Meaning                                   | Filled by     |
|-----------------|-------------------------------------------|---------------|
| `Name`          | Employee name                             | User          |
| `Address`       | Employee address                          | User          |
| `Employer`      | Employer name                             | User          |
| `EmployeeID`    | Employee ID                               | User          |
| `HoursWorked`   | Weekly work hours                         | User          |
| `payperhour`    | Hourly pay rate                           | User          |
| `OverTimeBonus` | Overtime pay                              | Computed      |
| `TaxValue`      | Monthly tax                               | Computed      |
| `Payable`       | Weekly gross pay                          | Computed      |
| `NetPayable`    | Monthly net pay                           | Computed      |
| `GrossPayable`  | Declared (reserved; not displayed)        | —             |
| `TimeOfOrder`   | Declared (reserved)                       | —             |
| `Date`          | Today's date (`dd/mm/YYYY`)               | Auto on start |

### Functions

- **`monthlypay()`** — reads `HoursWorked` and `payperhour`, runs the calculation, and populates `OverTimeBonus`, `Payable` (weekly gross), `TaxValue`, and `NetPayable`. Bound to the **Monthly Salary** button.
- **`payslipinfo()`** — clears the payslip area and writes a formatted payslip from the current values. Bound to the **Print Payslip** button.
- **`reset()`** — clears every input/output field and empties the payslip. Bound to the **Reset System** button.
- **`exit()`** — shows a yes/no confirmation; if confirmed, destroys the window. Bound to the **Exit System** button.

### Calculation logic

Given `weeklyworkhours` (H) and `hourlywage` (W):

1. **Overtime hours**: `overtimehours = H - 40` (40 = 8 hrs/day × 5 working days).
2. **Overtime pay**: `overtimepay = overtimehours × W × 1.5` (overtime is paid at 1.5× the base rate).
3. **Weekly gross pay** (`Payable`):
   - If `overtimehours > 0`: `grosspay = W × H + overtimepay − (overtimehours × W)`
     (the subtraction avoids double-counting the base rate for overtime hours).
   - Otherwise: `grosspay = W × H`.
4. **Monthly tax** (`TaxValue`): `grosspay × 4 × 0.2` — i.e. 20% of monthly gross, where `× 4` approximates 4 weeks per month.
5. **Monthly net pay** (`NetPayable`): `(grosspay × 4) − tax`.

**Worked example** — 45 hours at INR 200/hour:

- Overtime hours = `45 − 40 = 5`
- Overtime pay = `5 × 200 × 1.5 = 1500`
- Weekly gross = `200 × 45 + 1500 − (5 × 200) = 9000 + 1500 − 1000 = 9500`
- Monthly tax = `9500 × 4 × 0.2 = 7600`
- Monthly net = `(9500 × 4) − 7600 = 38000 − 7600 = 30400`

All monetary fields are formatted to two decimals and prefixed with `INR`.

## Theming / customization

Colors and fonts are defined once near the top of `mp3new.py`:

- `COLORS` — a dictionary of the palette (background, surfaces, accent, success, danger, etc.). Change a value here to restyle the whole app.
- `FONT_FAMILY` and the `F_*` font tuples — control typography (titles, labels, entries, buttons, and the payslip text).

Because every widget pulls from these, re-theming is a matter of editing the palette rather than touching individual widgets.

## Usage walkthrough

1. Launch the app (`python3 mp3new.py`).
2. Enter **Employee Name**, **Address**, **Employer**, and **Employee ID** (optional for the math, used on the payslip).
3. Enter **Weekly Work Hrs** and **Hourly Pay** (required for the calculation).
4. Click **Monthly Salary** — the overtime, weekly gross, monthly tax, and monthly net fields fill in.
5. Click **Print Payslip** — a formatted payslip appears in the right panel.
6. Click **Reset System** to clear everything, or **Exit System** to close (with confirmation).

## Known behavior & limitations

- **Numeric input is required** for Weekly Work Hrs and Hourly Pay. Leaving them blank or entering non-numeric text when clicking **Monthly Salary** raises a `ValueError` (there is no input validation dialog).
- Computed monetary fields are stored as the string form of a `("INR", "<amount>")` tuple, so the entries and payslip display them as `INR <amount>`.
- Tax is a flat 20% estimate and months are approximated as exactly 4 weeks; the tool is a learning/demo project, not a payroll-compliance system.
- The payslip is displayed on screen only; there is no file export or printing.
