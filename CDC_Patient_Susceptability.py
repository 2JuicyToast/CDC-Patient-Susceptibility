pList = [[1, 3, "A+", "Harper Vance"],
    [1, 6, "O+", "Kai Mercer"],
    [1, 11, "B-", "Rowan Pike"],
    [2, 5, "AB+", "Tessa Yuan"],
    [2, 14, "A-", "Jalen Cross"],
    [2, 17, "O-", "Lila Rhames"],
    [3, 28, "B+", "Mira Solis"],
    [3, 37, "AB-", "Nolan Graves"],
    [4, 40, "AB+", "Elias Thorn"]]

h_Curable = []    # likely
m_Curable = []  # moderately
u_Curable = []  # unlikely
n_Curable = [] # dead

resistance = 0
susceptibility = 0

def patient_Data(patient_num):
    global resistance, susceptibility
    
    # check Zombie Type
    if pList[patient_num][0] == 1:
        susceptibility += 10
    elif pList[patient_num][0]  == 2:
        susceptibility += 40
    elif pList[patient_num][0]  == 3:
        susceptibility += 65
    elif pList[patient_num][0]  == 4:
        susceptibility += 85
        
    # check Time since bite
    if pList[patient_num][1] < 7:
        susceptibility += 10
    elif pList[patient_num][1] >= 7 and pList[patient_num][1] <= 21:
        susceptibility += 25
    else:
        susceptibility += 50
        
    #check blood type
    if pList[patient_num][2] == "A+" or pList[patient_num][2] == "A-":
        if pList[patient_num][2] == "A-":
            resistance -= 5
        else:
            resistance += 5
            
    elif pList[patient_num][2] == "B+" or pList[patient_num][2] == "B-":
        if pList[patient_num][2] == "B-":
            resistance += 5
        else:
            resistance -= 5
            
    elif pList[patient_num][2] == "AB+" or pList[patient_num][2] == "AB-":
        if pList[patient_num][2] == "AB-":
            resistance -= 10
        else:
            resistance += 10

    elif pList[patient_num][2] == "O+" or pList[patient_num][2] == "O-":
        if pList[patient_num][2] == "O-":
            resistance += 10
        else:
            resistance -= 10 
    
    # calculate end susceptability
    susceptibility = susceptibility - resistance
 
    # determine status
    if susceptibility <= 25:
        h_Curable.append(pList[patient_num][3])
    elif susceptibility > 25 and susceptibility <= 50:
        m_Curable.append(pList[patient_num][3])
    elif susceptibility > 50 and susceptibility <=75:
        u_Curable.append(pList[patient_num][3])
    else:
        n_Curable.append(pList[patient_num][3])
    
    resistance = 0
    susceptibility = 0


def hospital_Status():
    if len(h_Curable) > 0:
        print(h_Curable, "patients are highly curable, therefore less urgent.")
    
    if len(m_Curable) > 0:
        print(m_Curable, "patients are moderately curable, therefore moderately urgent.")
    
    if len(u_Curable) > 0:
        print(u_Curable, "patients are unlikely curable, therefore extremely urgent.")
    
    if len(n_Curable) > 0:
        print(n_Curable, "patients are deceased.")