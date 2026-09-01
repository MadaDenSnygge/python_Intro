def codons_extract(DNA,int):
    list = []
    temp_string = ""
    DNA = DNA[int:]#removes first chars depending on int
    for char in DNA:
        temp_string += char
        if len(temp_string) == 3:
            list.append(temp_string.upper())
            temp_string = ""
    return list

def protein_extract(codons_list, start_list , stop_list):
    index = 0
    stop = False
    new_list = []
    #for loop to find the starting codon
    for codon in codons_list:
        if codon in start_list:
            codons_list = codons_list[index:]
            #for loop to add all codons before and including stop codon
            for codon in codons_list:
                new_list.append(codon.upper())
                if codon in stop_list:
                    stop = True #Checks if there is a stop
                    break
        if stop == True:
            break
        index += 1
    if stop == True:     
        return new_list
    else:
        return []

def aa_count(codons_list,genetic_code_dict):
    new_dict = {}
    for codon in codons_list:
        if codon in genetic_code_dict:
            #checks if it already exists and adds plus one insetad
            if genetic_code_dict[codon] in new_dict:
                new_dict[genetic_code_dict[codon]] +=1
            else:
                new_dict[genetic_code_dict[codon]] = 1
    return new_dict

def read_dna(sequence,file):
    file = open(file).read()
    temp_string = ""
    new_string = ""
    for char in file:
        temp_string += char
        if sequence in temp_string:
            break
    
    file = file[len(temp_string):]
    for char in file:
        if char.isalpha():
            new_string += char
        if char == ">":
            break    
    
    return new_string.upper()

def composition(sequence_identifier,file_path,genetic_code_dict,start_codons,stop_codons):
    DNA = read_dna(sequence_identifier,file_path)
    if DNA == "":
        print("Error: the sequence is not in the file")
        return
    for x in range(3):
        dna = codons_extract(DNA,x)
        protein_list = protein_extract(dna,start_codons,stop_codons)
        if protein_list == []:
            print(f"Frame {x}: no valid protein")
        else:
            print(f"Frame {x}:")
            print("protein:",protein_list)
            print("amino acid count:",aa_count(protein_list, genetic_code_dict))