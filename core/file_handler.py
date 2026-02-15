import csv
import os
 
file_path = "data/candidates.csv"

# SAVE DATA

os.makedirs("data",exist_ok = True)
def save_candidate(data):

    file_exist = os.path.isfile(file_path)

    with open(file_path,"a",newline = "") as file:
        writer = csv.writer(file)
        if not file_exist:
            writer.writerow(["Name","Skills","Experience","CTC","Education","Score","Status"])
        writer.writerow(data)

# LOAD DATA

def load_candidates():
    candidates = []
    file_exist = os.path.isfile(file_path)
    if not file_exist:
        return candidates
    else:
        with open(file_path,"r",newline = "") as file:
            
            reader = csv.reader(file)
            next(reader,None)
            for row in reader:
                candidates.append(row)
            return candidates


