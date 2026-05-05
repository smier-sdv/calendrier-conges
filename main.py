import datetime
import db_init_ as db_init
from tkinter import *
from tkinter import messagebox
from tkcalendar import Calendar

root = Tk()
root.title("Système de Congés - Calendar")
root.geometry("1000x800")

selected_employee = None

def select_staff(name):
    global selected_employee
    selected_employee = name
    # Récupérer les infos actuelles
    staff_list = db_init.get_staff()
    emp_data = next((e for e in staff_list if e['employes'] == name), None)
    
    if emp_data:
        my_label.config(text=f"Employé sélectionné : {name} | Congés restants : {emp_data['congees']}")
        btn_reserver.pack(pady=10)

def reserver_conge():
    global selected_employee
    if not selected_employee:
        messagebox.showwarning("Erreur", "Veuillez d'abord choisir un employé")
        return

    # Récupérer la date du calendrier
    date_str = cal.get_date()
    date_obj = cal.selection_get()

    # Mettre à jour la base de données
    nouveau_solde = db_init.update_leave(selected_employee)

    if nouveau_solde is not None:
        # Changer la couleur dans le calendrier
        cal.calevent_create(date_obj, f"{selected_employee}", "conge")
        cal.tag_config("conge", background="red", foreground="white")
        
        #Message de confirmation et MAJ interface
        messagebox.showinfo("Succès", f"Journée du {date_str} réservée pour {selected_employee}")
        select_staff(selected_employee) 
    else:
        messagebox.showerror("Erreur", "Nombre de congés insuffisant !")

def show_employees():
    for widget in choixframe.winfo_children():
        widget.destroy()
        
    staff = db_init.get_staff()
    for employee in staff:
        name = employee['employes']
        Button(choixframe, text=name, 
               command=lambda n=name: select_staff(n)).pack(pady=2, fill="x")

#Interface:
# Calendrier
cal = Calendar(root, selectmode="day", year=2026, month=4, day=15, 
               mindate=datetime.date(2025, 12, 31), 
               maxdate=datetime.date(2027, 1, 1))
cal.pack(pady=20, fill="both", expand=True)

# Conteneur latéral pour les employés
choixframe = LabelFrame(root, text="Liste des employés", padx=10, pady=10)
choixframe.pack(side=LEFT, padx=20, pady=20, fill="y")

# Zone d'information et actions
info_frame = Frame(root)
info_frame.pack(pady=20)

my_label = Label(info_frame, text="Veuillez sélectionner un employé", font=("Arial", 12))
my_label.pack()

btn_reserver = Button(info_frame, text="Valider le congé pour cette date", 
                      bg="green", fg="white", command=reserver_conge)

# Charger la liste initiale
show_employees()

root.mainloop()
