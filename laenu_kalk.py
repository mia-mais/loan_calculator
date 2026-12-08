def read_number(prompt, minimum, maximum): # Küsib arvu uuesti, kuni see jääb lubatud vahemikku(min/max). Sobib nii koma kui ka punkt
    while True:# Kordab küsimist, kuni kasutaja sisestab lubatud arvu
        text = input(prompt).strip()# Eemaldab sisendi äärtest tühikud
        text = text.replace(",", ".") # Lubab sisestada ka komaga arvu
        try: # Proovib sisendi komaarvuks teisendada
            number = float(text) # Teisendab teksti komaarvuks
        except ValueError: # Kuvab veateate ja küsib uuesti, kui sisendit ei saa arvuks teha
            print("Enter a number, for example 12.5.")  # Näitab sobivat sisendit
            continue # Läheb tagasi küsimuse juurde
        if minimum <= number <= maximum: # Tagastab arvu, kui see jääb lubatud vahemikku
            return number # Annab sobiva arvu tagasi
        print(f"Enter a number between {minimum} and {maximum}.") # Näitab piire

def read_integer(prompt, minimum, maximum): # Küsib täisarvu uuesti, kuni see jääb lubatud vahemikku
    while True: # Kordab küsimist, kuni kasutaja sisestab lubatud täisarvu
        try: # Küsib sisestust ja proovib saadud teksti täisarvuks teisendada
            number = int(input(prompt)) # Küsib ja teisendab vastuse täisarvuks
        except ValueError: # Kuvab veateate ja küsib uuesti, kui sisendit ei saa täisarvuks teha
            print("Enter a whole number, for example 12.") # Nätab sobivat sisendit
            continue # Läheb tagasi küsimuse juurde
        if minimum <= number <= maximum: # Tagastab täisarvu, kui see jääb lubatud vahemikku
            return number # Annab sobiva täisarvu tagasi
        print(f"Enter a whole number between {minimum} and {maximum}.") # Näitab piire

def calculate_schedule(amount, annual_rate, months): # Arvutab iga kuu põhiosa, intressi, kuumakse ja laenujäägi
    monthly_rate = annual_rate / 100 / 12 # Teeb aastaprotsendist ühe kuu määra
    principal_payment = amount / months # Jagab algse laenusumma kuude vahel võrdselt
    schedule = [] # Siia koguneb üks rida iga kuu kohta
    for month in range(1, months + 1): # Arvutab iga kuu makse ja jäägi ning lisab need graafikusse
        remaining_months = months - month + 1 # Loeb praeguse kuu veel tasumata kuude hulka
        balance_before = principal_payment * remaining_months # Arvutab jäägi enne selle kuu makset
        interest = balance_before * monthly_rate# Arvutab kuu intressi jäägilt
        monthly_payment = principal_payment + interest # Liidab põhiosa ja intressi
        balance_after = balance_before - principal_payment # Lahutab jäägist tasutud põhiosa
        row = (month, principal_payment, interest, monthly_payment, balance_after) # Paneb kuu andmed kokku
        schedule.append(row) # Lisab kuu andmed graafikusse
    return schedule # Annab kogu graafiku tagasi

def calculate_totals(schedule): # Liidab kuumaksed ja intressid eraldi ning tagastab mõlemad summad
    total_paid = 0 # Alguses pole makseid liidetud
    total_interest = 0 # Alguses pole intressi liidetud
    for row in schedule: # Liidab igast graafiku reast eraldi kuumakse ja intressi
        total_paid += row[3] # Liidab juurde neljanda väärtuse ehk kuumakse
        total_interest += row[2] # Liidab juurde kolmanda väärtuse ehk intressi
    return total_paid, total_interest# Annab mõlemad summad tagasi

def get_loan_schedule(title): # Küsib laenusumma, aastaintressi ja kuude arvu ning tagastab maksegraafiku
    # Mul on read_number() ja read_integer() juba olemas. Kuidas ma saan kõigepealt kuvada laenu pealkirja ja siis küsida laenusummat, aastaintressi ja laenu pikkust kuudes? Laenusumma võiks olla 1 kuni 10 miljonit eurot, intress 0–100% ja laenu pikkus 1–600 kuud.
    print(f"\n{title}") # Näitab, millise laenu andmeid küsitakse (AI abga)
    amount= read_number("Loan amount in euros: ", 1, 10000000) # Küsib algsummat (AI abiga)
    annual_rate = read_number("Annual interest rate (%): ", 0, 100) # Lubab ka nullintresi (AI abiga)
    months= read_integer("Loan term in months: ", 1, 600) # Küsib kuude arvu (AI abiga)
    return calculate_schedule(amount, annual_rate, months) # Annab nende andmetega maksegraafiku

def format_money(amount): # Vormistab summa kahe komakoha, kümnendkoma ja euromärgiga
    # Mul on summa muutujas amount. Kuidas ma saan selle Pythonis nii vormistada, et näiteks 12.5 muutuks kujule 12,50 €?
    return f"{amount:.2f} €".replace(".", ",") # Kuvab summa kahe komakohaga (AI abiga)

def print_summary(schedule): # Kuvab esimese ja viimase kuumakse, intresside summa ja kogu tagasimakse
    first_payment = schedule[0][3] # Võtab esimesest reast kuumakse
    last_payment = schedule[-1][3] # Võtab viimasest reast kuumakse
    total_paid, total_interest = calculate_totals(schedule) # Arvutab summad
    print("\nLOAN SUMMARY") # Kuvab tulemuste pealkirja
    # AI prompt mida kasutasin, et koostada järgmiseid koodiridu: Mul on laenumaksed juba arvutatud. Kuidas ma saan Pythonis kuvada esimese ja viimase kuumakse, kogu intressi ja summa, mis tuleb kokku tagasi maksta? Mul on format_money() juba olemas.
    print(f"First monthly payment: {format_money(first_payment)}") # Kuvab esimese makse (AI abiga)
    print(f"Last monthly payment: {format_money(last_payment)}") # Kuvab viimase makse (AI abiga)
    print(f"Total interest: {format_money(total_interest)}") # Kuvab kogu intressi (AI abiga)
    print(f"Total repayment: {format_money(total_paid)}") # Kuvab kõik maksed kokku (AI abiga)

def show_loan_summary(): # Küsib laenuandmed, laseb arvutada maksegraafiku ja kuvab kokkuvõtte
    loan_schedule = get_loan_schedule("Loan calculator") # Küsib laenu andmed ja arvutab maksed
    print_summary(loan_schedule) # Kuvab arvutuse tulemused
#kuude kaupa maksegraafiku kuvamine
def print_schedule(schedule): # Kuvab laenu maksegraafiku kuude kaupa
    print("\nMONTHLY PAYMENT SCHEDULE") # Kuvab maksegraafiku pealkirja
    print("-" * 95) # Kuvab tabeli ülemise eraldusjoone
    print(f"{'Month':<10}{'Principal':<20}{'Interest':<20}{'Payment':<20}{'Balance':<20}") # Kuvab tabeli veergude pealkirjad
    print("-" * 95) # Kuvab pealkirjade alla eraldusjoone

    for row in schedule: # Käib läbi kõikide kuude andmed maksegraafikus
        month, principal, interest, payment, balance = row # Võtab ühest reast välja kuu, põhiosa, intressi, kuumakse ja jäägi
        print(f"{month:<10}{format_money(principal):<20}{format_money(interest):<20}{format_money(payment):<20}{format_money(balance):<20}") # Kuvab ühe kuu andmed tabeli kujul

    print("-" * 95) # Kuvab tabeli alumise eraldusjoone

    total_paid, total_interest = calculate_totals(schedule) # Arvutab kogu tagasimakse ja intresside summa
    print(f"Total interest: {format_money(total_interest)}") # Kuvab kogu intresside summa
    print(f"Total repayment: {format_money(total_paid)}") # Kuvab kogu tagasimakstava summa
#laenude võrdlemine
def compare_loans(): # Küsib kahe laenu andmed ja võrdleb nende kogumakseid
    print("\nFIRST LOAN") # Kuvab esimese laenu pealkirja
    loan1 = get_loan_schedule("First loan") # Küsib esimese laenu andmed ja arvutab maksegraafiku

    print("\nSECOND LOAN") # Kuvab teise laenu pealkirja
    loan2 = get_loan_schedule("Second loan") # Küsib teise laenu andmed ja arvutab maksegraafiku

    total_paid1, total_interest1 = calculate_totals(loan1) # Arvutab esimese laenu kogumakse ja intressid
    total_paid2, total_interest2 = calculate_totals(loan2) # Arvutab teise laenu kogumakse ja intressid

    print("\nLOAN COMPARISON") # Kuvab laenude võrdluse pealkirja
    print("-" * 45) # Kuvab eraldusjoone

    print(f"{'':<20}{'Loan 1':<15}{'Loan 2':<15}") # Kuvab võrdlustabeli veergude pealkirjad
    print("-" * 45) # Kuvab pealkirjade alla eraldusjoone

    print(f"{'Total interest:':<20}{format_money(total_interest1):<15}{format_money(total_interest2):<15}") # Kuvab mõlema laenu intresside summa
    print(f"{'Total repayment:':<20}{format_money(total_paid1):<15}{format_money(total_paid2):<15}") # Kuvab mõlema laenu kogumakse

    print("-" * 45) # Kuvab tabeli alumise eraldusjoone

    difference = abs(total_paid1 - total_paid2) # Arvutab laenude kogumaksete erinevuse positiivse arvuna

    if total_paid1 < total_paid2: # Kontrollib, kas esimene laen on odavam
        print(f"Loan 1 is cheaper by {format_money(difference)}.") # Kuvab, kui palju esimene laen on odavam
    elif total_paid2 < total_paid1: # Kontrollib, kas teine laen on odavam
        print(f"Loan 2 is cheaper by {format_money(difference)}.") # Kuvab, kui palju teine laen on odavam
    else: # Käivitub, kui mõlema laenu kogumakse on sama
        print("Both loans have the same total repayment.") # Kuvab teate, et mõlemad laenud maksavad kokku sama palju
#põhimenüü
def main_menu(): # Kuvab põhimenüü ja võimaldab kasutajal valida tegevuse
    while True: # Kordab menüü kuvamist seni, kuni kasutaja valib väljumise
        print("\n========== LOAN CALCULATOR ==========") # Kuvab programmi pealkirja
        print("1. Loan summary") # Kuvab esimese valiku laenu kokkuvõtte jaoks
        print("2. Monthly payment schedule") # Kuvab teise valiku kuude maksegraafiku jaoks
        print("3. Compare two loans") # Kuvab kolmanda valiku kahe laenu võrdlemiseks
        print("4. Exit") # Kuvab neljanda valiku programmist väljumiseks
        print("=====================================") # Kuvab menüü alumise eraldusjoone

        choice = input("Choose an option (1-4): ").strip() # Küsib kasutajalt menüü valikut ja eemaldab tühikud

        if choice == "1": # Kontrollib, kas kasutaja valis esimese võimaluse
            show_loan_summary() # Käivitab laenu kokkuvõtte kuvamise

        elif choice == "2": # Kontrollib, kas kasutaja valis teise võimaluse
            schedule = get_loan_schedule("Loan calculator") # Küsib laenu andmed ja arvutab maksegraafiku
            print_schedule(schedule) # Kuvab maksegraafiku kuude kaupa

        elif choice == "3": # Kontrollib, kas kasutaja valis kolmanda võimaluse
            compare_loans() # Käivitab kahe laenu võrdlemise

        elif choice == "4": # Kontrollib, kas kasutaja valis programmist väljumise
            print("Thank you for using the loan calculator!") # Kuvab tänusõnumi kasutajale
            break # Lõpetab menüü tsükli ja programmi töö

        else: # Käivitub, kui kasutaja sisestas vale menüüvaliku
            print("Invalid choice. Please select 1, 2, 3 or 4.") # Kuvab veateate ja palub valida uuesti


main_menu() # Käivitab programmi põhimenüü
