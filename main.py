#main.py
from js import document, console
from pyscript import display

def general_weighted_average(e=None):
    try:
        #Clear previous results
        document.getElementById('student_info').innerText = ""
        document.getElementById('summary').innerText = ""
        document.getElementById('output').innerText = ""

  
        def get_str(id):
            el = document.getElementById(id)
            return el.value.strip() if el is not None else ""

        def get_num(id):
            el = document.getElementById(id)
            if el is None:
                return 0.0
            v = el.value
            if v is None or str(v).strip() == "":
                return 0.0
            try:
                return float(v)
            except ValueError:
               
                console.warn(f"Couldn't parse '{v}' from #{id} as float. Using 0.")
                return 0.0

        #Read inputs
        first_name = get_str("first_name")
        last_name  = get_str("last_name")

        science = get_num("science")
        math    = get_num("math")
        english = get_num("english")
        filipino= get_num("filipino")
        ict     = get_num("ict")
        pe      = get_num("pe")

       
        weighted_sum = (
            science * 5 +
            math * 5 +
            english * 5 +
            filipino * 3 +
            ict * 2 +
            pe * 1
        )

        total_units = (5 * 3) + 3 + 2 + 1  # 21
        gwa = weighted_sum / total_units if total_units else 0.0

        #Display results 
        display(f"Name: {first_name} {last_name}", target="student_info")

        summary_text = (
            f"Science: {science:.0f}\n"
            f"Math: {math:.0f}\n"
            f"English: {english:.0f}\n"
            f"Filipino: {filipino:.0f}\n"
            f"ICT: {ict:.0f}\n"
            f"PE: {pe:.0f}\n"
        )
        display(summary_text, target="summary")
        display(f"Your general weighted average is {gwa:.2f}", target="output")

    
    