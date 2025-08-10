# Create input.txt with at least five lines of text
with open('input.txt', 'w') as file:
    file.write('Hello world\n')
    file.write('This is a test\n')
    file.write('Python programming\n')
    file.write('Learning is fun\n')
    file.write('Good luck!\n')

# Read, process, and write to output.txt
with open('input.txt', 'r') as file:
    content = file.read()
    word_count = len(content.split())
    upper_content = content.upper()

with open('output.txt', 'w') as file:
    file.write(f'Word count: {word_count}\n')
    file.write(upper_content)

# Print success message
print("New file is created successfully!")