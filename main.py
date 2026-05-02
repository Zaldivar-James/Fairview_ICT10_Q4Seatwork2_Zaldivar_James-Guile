class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}."


# Initial classmates
classmates = [
    Classmate("Kristine", "Amethyst", "Math"),
    Classmate("Jean", "Amethyst", "Science"),
    Classmate("Hariette", "Amethyst", "English"),
    Classmate("Jubilee", "Amethyst", "Math"),
    Classmate("Vivian", "Amethyst", "History")
]

from js import document, alert

def add_classmate(event=None):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    if name and section and subject:
        classmates.append(Classmate(name, section, subject))
        alert("Classmate added successfully!")
    else:
        alert("Please fill in all fields.")

def show_classmates(event=None):
    listDiv = document.getElementById("list")
    listDiv.innerHTML = ""
    for mate in classmates:
        p = document.createElement("p")
        p.className = "classmate"
        p.textContent = mate.introduce()
        listDiv.appendChild(p)
