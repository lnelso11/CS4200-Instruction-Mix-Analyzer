# CS4200 Instruction Mix Analyzer

## Project Overview

This project demonstrates a Instruction Mix Analyzer for simple RISC-V style assembly programs. 

The program reads the instructions from a .txt file, then classifies the instructions by type, and prints out the percentage of each instruction type category

## Instruction Categories

The program reads for the four differnt instruction types:

1. ALU instructions
2. Memory instructions
3. Branch instructions
4. Other instructions

## Concept

Instruction mix analysis is useful in computer architechture because it helps describe the types and behaviors of a program.

For example, a program with many ALU instructions is more of a computational heavy program. A program that has many more memory instructions depends more on load and store operations.
A program that has many branch instructions could be more affected by control flow. 

## Files

1. "main.py" - the python source code
2. "sample_program.txt" - an example of a RISC-V style input program used for testing source code
3. "results.txt" - the output recieved from running the sample_program.txt
4. "program_output.png" - Screenshot of the command prompt after running the program
5. "presentation.pptx" - project presentation slides

## Running Code

Simply open the project folder in command prompt. Then run the command: python main.py