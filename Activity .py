output = open('Updated_File.txt','w')

input_file = open('My_File.txt','r')    

lines_seen_so_far = set()
print("ELiminating duplicate lines from the file...")
for line in input_file:

    if line not in lines_seen_so_far:
        
        output.write(line)

        lines_seen_so_far.add(line)

input_file.close()
output.close()