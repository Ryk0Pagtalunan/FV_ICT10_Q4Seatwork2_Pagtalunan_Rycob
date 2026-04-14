from pyscript import display, document

class Classmate:
    def __init__(self,name,section,favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduction(self):
        return f"""Hi! I'm {self.name}, I'm from {self.section} and my favorite subject is {self.favorite_subject}!"""

cnames = [
    Classmate("Arabella", "Emerald", "Social Studies"),
    Classmate("Emille", "Emerald", "Math"),
    Classmate("Gianna", "Emerald", "PE"),
    Classmate("Lian", "Emerald", "Science"),
    Classmate("Lucas", "Emerald", "Math"),
    Classmate("Miguel", "Emerald", "Science")
]

def introduce(e):
    document.getElementById('output').innerHTML = " "
    for cname in cnames:
        display(cname.introduction(), target="output")

def addc(e):
    new_cname = document.getElementById("cname").value
    new_csection = document.getElementById("csection").value
    new_cfavsub = document.getElementById("cfavsub").value

    if new_cname:
        if new_csection:
            if new_cfavsub:
                pass
                newc = Classmate(new_cname, new_csection, new_cfavsub)
                cnames.append(newc)
                display("New Classmate Added!", target="output")
                document.getElementById("cname").value = ""
                document.getElementById("csection").value = ""
                document.getElementById("cfavsub").value = ""
            else:
                display("Classmate Addition Failed...", target="output")
                display("~Missing Favorite Subject~", target="output")
        else:
            display("Classmate Addition Failed...", target="output")
            display("~Missing Section, and Favorite Subject~", target="output")
    else:
        display("Classmate Addition Failed...", target="output")
        display("~Missing Name, Section, and Favorite Subject~", target="output")