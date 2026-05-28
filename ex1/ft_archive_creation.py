import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return

    filename = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    try:
        file = open(filename, 'r')
        content = file.read()
        print("---")
        print(content, end='')
        print("---")
        file.close()
        print(f"File '{filename}' closed.")
    except Exception as e:
        print(f"Error opening file '{filename}': {e}")
        return

    # Transformer le contenu
    transformed_lines = [line.rstrip() + '#' for line in content.splitlines()]
    transformed_content = '\n'.join(transformed_lines) + '\n'

    print("Transform data:")
    print("---")
    print(transformed_content, end='')
    print("---")

    # Demander le nom du nouveau fichier
    new_filename = input("Enter new file name (or empty): ").strip()
    if not new_filename:
        print("Not saving data.")
        return

    try:
        new_file = open(new_filename, 'w')
        new_file.write(transformed_content)
        new_file.close()
        print(f"Data saved in file '{new_filename}'.")
    except Exception as e:
        print(f"Error saving file '{new_filename}': {e}")

if __name__ == "__main__":
    main()
