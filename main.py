from pyscript import Element

def Compute(e=None):
    print("Compute clicked")
    fname = Element("Fname").element.value
    lname = Element("Lname").element.value

    Science = float(Element("science").element.value)
    Math = float(Element("Math").element.value)
    English = float(Element("English").element.value)
    ICT = float(Element("ICT").element.value)
    Filipino = float(Element("Filipino").element.value)
    PE = float(Element("PE").element.value)

    # Compute Average
    averagegrade = round((Science + Math + English + ICT + Filipino + PE) / 6, 2)

    Element("name").write(f"Name: {fname} {lname}")
    Element("grades").write(
        f"Science: {Science}<br>"
        f"Math: {Math}<br>"
        f"English: {English}<br>"
        f"ICT: {ICT}<br>"
        f"Filipino: {Filipino}<br>"
        f"PE: {PE}"
    )
    Element("average").write(f"Your General Weighted Average is: {averagegrade}")