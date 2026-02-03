PatientList = [[ZombieType, TimeInDays, BloodType, PatientName]]

HighlyCurable = []    # likely
DecentlyCurable = []  # moderately
UnlikelyCurable = []  # unlikely
Incurable = [] # dead

Resistance = 0
Susceptibility = 0

def Patient_Data(Patient):
    global Resistance, Susceptibility
  
    if Patient[ZombieType] == 1:
        Susceptibility += 10
    elif Patient[ZombieType] == 2:
        Susceptibility += 40
    elif Patient[ZombieType] == 3:
        Susceptibility += 65
    elif Patient[ZombieType] == 4:
        Susceptibility += 85
        
    if Patient[TimeInDays] < 7:
        Susceptibility += 10
    elif Patient[TimeInDays] >= 7 and Patient[TimeInDays] <= 21:
        Susceptibility += 25
    else:
        Susceptibility += 50
        
    if Patient[BloodType] == "A+" or Patient[BloodType] == "A-":
        if Patient[BloodType] == "A-":
            Resistance -= 5
        else:
            Resistance += 5
            
    elif Patient[BloodType] == "B+" or Patient[BloodType] == "B-":
        if Patient[BloodType] == "B-":
            Resistance += 5
        else:
            Resistance -= 5
            
    elif Patient[BloodType] == "AB+" Patient[BloodType] == "AB-":
        if Patient[BloodType] == "AB-":
            Resistance -= 10
        else:
            Resistance += 10

    elif Patient[BloodType] == "O+" or Patient[BloodType] == "O-":
        if Patient[BloodType] == "O-":
            Resistance += 10
        else:
            Resistance -= 10
        
    Susceptibility = Susceptibility - Resistance
    
    if Susceptibility <= 25:
        HighlyCurable.Add(Patient)
    elif Susceptibility > 25 and Susceptibility <= 50:
        DecentlyCurable.Add(Patient)
    else:
        UnlikelyCurable.Add(Patient)
    
    Resistance = 0
    Susceptibility = 0


def Hospital_Status():
    if Length(HighlyCurable) > 0:
        print(Length(HighlyCurable), "patients are highly curable, therefore less urgent.")
    
    if Length(DecentlyCurable) > 0:
        print(Length(DecentlyCurable), "patients are moderately curable, therefore moderately urgent.")
    
    if Length(UnlikelyCurable) > 0:
        print(Length(UnlikelyCurable), "patients are unlikely curable, therefore extremely urgent.")
    
    if Length(Incurable) > 0:
        print(Length(Incurable), "patients are unlikely curable, therefore extremely urgent.")