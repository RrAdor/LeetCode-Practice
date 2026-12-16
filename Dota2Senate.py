def predictPartyVictory(senate):
    radiant = []
    dire = []
    for i, s in enumerate(senate):
        if s == 'R':
            radiant.append(i)
        else:
            dire.append(i)
    while radiant and dire:
        r_index = radiant.pop(0)
        d_index = dire.pop(0)
        if r_index < d_index:
            radiant.append(r_index + len(senate))
        else:
            dire.append(d_index + len(senate))
    return "Radiant" if radiant else "Dire"

print(predictPartyVictory("RDD"))

