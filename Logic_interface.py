from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication, QMessageBox, QTableWidgetItem
from pickle import load, dump
from numpy import array

#les fonctions connecté par les boutons :
def ajouter():
    #les entrées
    e ={}
    num = w.numpat.text()
    nom = w.nompat.text()
    jour = w.jj.text()
    mois = w.mm.text()
    annee = w.aaaa.text() 
    tel = w.telpat.text()
   ##les conditions
   if ( not(num.isdigit()) or len(num) > 4):
       QMessageBox.critical(w,"Ereur","numéro invalid!")
   elif(not(alpha(nom)) or len(nom)>15 or len(nom) = 0):
       QMessageBox.critical(w,"Ereur","nom invalid!")
   elif(not(jour.isdigit() ) or not(mois.isdigit()) or not(annee.isdigit()) or len(annee) > 4):
       #traiter
       QMessageBox.critical(w,"Ereur","date invalid!")
   elif not(tel.isdigit()) or len(tel)!=8):
       QMessageBox.critical(w,"Ereur","telpat invalid!")
   else:
       e={}
       e["numdos"] = num
       e["nompat"] = nom
       e['naisspat'] = {}
       e["naisspat"]["J"]=int(jour)
       e["naisspat"]["M"] = int(mois)
       e["naisspat"]["A"] = int(annee)
       e['telpat'] = tel
       f = open("liste.dat","ab")
       dump(e,f)
       f.close()
       QMessage.information(w,"Ereur","patient enregistré!")
       
        

def afficher():
    f = open("liste.dat","rb")
    w.tab.setItem(l,0,QTableWidgetItem( e["numdos"]))
    w.tab.setItem(l,1,QTableWidgetItem(e["nompat"] ))
    w.tab.setItem(l,2,QTableWidgetItem(e["naisspat"]["J"] ))
    w.tab.setItem(l,3,QTableWidgetItem( e["naisspat"]["M"] ))
    w.tab.setItem(l,4,QTableWidgetItem(e["naisspat"]["A"]  ))
    w.tab.setItem(l,5,QTableWidgetItem(e['telpat'] ))
    
    

def chercher():
    pass
    
def alpha(nom):
    for i in range(len(mot)):
        if not("A" <=nom[i].upper()<="Z"):
            return False
    return True
# programme principale :
app = QApplication([])
w = loadUi("cabinet.ui")
w.show()
w.ajouter.clicked.connect(ajouter)
w.afficher.clicked.connect(afficher)
w.chercher.clicked.connect(chercher)
app.exec_()







##pp
