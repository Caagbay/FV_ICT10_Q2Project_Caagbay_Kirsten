
from pyscript import document




club_members = [
    "John Lennon",
    "Paul McCartney",
    "George Harrison",
    "Ringo Starr"
]

def check_membership(event=None):

    first_name = document.getElementById("fname").value
    last_name = document.getElementById("lname").value

    full_name = first_name + " " + last_name

    is_member = full_name.strip().lower() in [
        name.lower() for name in club_members
    ]

    if first_name.strip() == "" or last_name.strip() == "":
        document.getElementById("result").innerText = "Please enter your full name."

    elif is_member:
        document.getElementById("result").innerText = "Congratulations " + full_name + "! You are a member!"

    else:
        document.getElementById("result").innerText = "Sorry " + full_name + ", your name is not on the list."



non_metals = {
    "H": ("Hydrogen", 1, "1.008"),
    "HE": ("Helium", 2, "4.0026"),
    "C": ("Carbon", 6, "12.011"),
    "N": ("Nitrogen", 7, "14.007"),
    "O": ("Oxygen", 8, "15.999"),
    "F": ("Fluorine", 9, "18.998"),
    "NE": ("Neon", 10, "20.180"),
    "P": ("Phosphorus", 15, "30.974"),
    "S": ("Sulfur", 16, "32.06"),
    "CL": ("Chlorine", 17, "35.45"),
    "AR": ("Argon", 18, "39.948"),
    "SE": ("Selenium", 34, "78.971"),
    "BR": ("Bromine", 35, "79.904"),
    "KR": ("Krypton", 36, "83.798"),
    "I": ("Iodine", 53, "126.904"),
    "XE": ("Xenon", 54, "131.293"),
    "AT": ("Astatine", 85, "210"),
    "RN": ("Radon", 86, "222")
}

def search_element(event=None):

    Element1 = document.getElementById("Element1").value.strip().upper()

    result = non_metals.get(Element1, ("Element not found", "-", "-"))

    if result[0] == "Element not found":
        document.getElementById("symbol").innerText = "-"
        document.getElementById("name").innerText = result[0]
        document.getElementById("number").innerText = result[1]
        document.getElementById("mass").innerText = result[2]

    else:
        document.getElementById("symbol").innerText = Element1
        document.getElementById("name").innerText = result[0]
        document.getElementById("number").innerText = result[1]
        document.getElementById("mass").innerText = result[2]



gr7 = {"John Lennon", "Irene Velasco", "Lance Cruz", "Paul Reyes"}
gr8 = {"Andrea Geronimo", "Isabelle Lim", "Charlize Juan", "Aaron de Guzman"}
gr9 = {"Neil Guzman", "Eliana Darjuan", "Korn de Leon"}
gr10 = {"David Denum", "Elijah Herrero"}

all_members = gr7 | gr8 | gr9 | gr10

def getData(event=None):

    first = document.getElementById("first").value.strip()
    last = document.getElementById("last").value.strip()

    if first and last:
        all_members.add(f"{first} {last}".title())

    members_list = "<br>".join(sorted(all_members))

    document.getElementById("output1").innerHTML = f"""
        <b>ALL MEMBERS:</b><br>
        {members_list}
        <br><br>
        TOTAL MEMBERS: {len(all_members)}
    """
