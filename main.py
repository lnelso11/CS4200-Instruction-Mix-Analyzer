# Lucas Nelson
# CS4200
# Instruction Mix Analyzer for RISC-V

#instruction categories
ALU_INSTRUCTIONS = {
    "add", "sub", "addi", "and", "or", "xor"
}

MEMORY_INSTRUCTIONS = {
    "lw", "sw"
}

BRANCH_INSTRUCTIONS = {
    "beq", "bne", "jal"
}

#determine the instruction category
def classify_instruction(line):
    line = line.strip().lower()
    
    if line == "" or line.startswith("#"):
        return None
    
    opcode = line.split()[0]
    
    if opcode in ALU_INSTRUCTIONS:
        return "ALU"
    elif opcode in MEMORY_INSTRUCTIONS:
        return "Memory"
    elif opcode in BRANCH_INSTRUCTIONS:
        return "Branch"
    else:
        return "Other"

#read the program file and count the instructions
def analyze_program(filename):
    counts = {
        "ALU": 0,
        "Memory": 0,
        "Branch": 0,
        "Other": 0
    }
    
    total_instructions = 0
    
    with open(filename, "r") as file:
        for line in file:
            category = classify_instruction(line)
            
            if category is not None:
                counts[category] += 1
                total_instructions += 1
    
    return counts, total_instructions

#display the final results
def display_results(counts, total_instructions):
    print("Instruction Mix Analysis")
    print("------------------------")
    print(f"Total Instructions: {total_instructions}")
    print()
    
    for category in counts:
        count = counts[category]
        
        if total_instructions > 0:
            percentage = (count / total_instructions) * 100
        else:
            percentage = 0
            
        print(f"{category} Instructions: {count} ({percentage:.2f}%)")

#main function
def main():
    filename = "sample_program.txt"
    
    counts, total_instructions = analyze_program(filename)
    
    display_results(counts, total_instructions)
    
if __name__ == "__main__":
    main()
