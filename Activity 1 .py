with open('Python .txt', 'w') as file:
    file.write('Python is a high-level, interpreted programming language that is widely used for various applications, including web development, data analysis, artificial intelligence, and more. It is known for its simplicity and readability, making it an excellent choice for beginners and experienced programmers alike.')

file.close()

with open('Python .txt', 'r') as file:
    data = file.readlines()
    print("Words in the file:")    
    for line in data:
        words = line.split()
        for word in words:
            print(word) 
file.close()

