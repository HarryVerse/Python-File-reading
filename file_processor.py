#!/usr/bin/env python3
"""
File Read & Write Challenge with Error Handling
This program reads a file, modifies its content, and writes to a new file.
"""

import os
import sys


def read_file(filename):
    """
    Read content from a file with error handling.
    
    Args:
        filename (str): The name of the file to read
        
    Returns:
        str: The content of the file
        
    Raises:
        FileNotFoundError: If the file doesn't exist
        PermissionError: If the file can't be read due to permissions
        IOError: For other I/O related errors
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            print(f"✅ Successfully read {len(content)} characters from '{filename}'")
            return content
    except FileNotFoundError:
        raise FileNotFoundError(f"❌ Error: The file '{filename}' does not exist.")
    except PermissionError:
        raise PermissionError(f"❌ Error: Permission denied to read '{filename}'.")
    except IOError as e:
        raise IOError(f"❌ Error: Could not read file '{filename}': {e}")


def modify_content(content):
    """
    Modify the content by adding a header and footer.
    
    Args:
        content (str): The original content
        
    Returns:
        str: The modified content
    """
    # Add a header with processing timestamp
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    header = f"{'='*50}\n"
    header += f"PROCESSED FILE - {timestamp}\n"
    header += f"{'='*50}\n\n"
    
    # Add line numbers to each line
    lines = content.splitlines()
    numbered_lines = []
    for i, line in enumerate(lines, 1):
        numbered_lines.append(f"{i:3d}: {line}")
    
    numbered_content = '\n'.join(numbered_lines)
    
    # Add a footer
    footer = f"\n\n{'='*50}\n"
    footer += f"END OF PROCESSED FILE\n"
    footer += f"Total lines: {len(lines)}\n"
    footer += f"{'='*50}\n"
    
    return header + numbered_content + footer


def write_file(filename, content):
    """
    Write content to a new file with error handling.
    
    Args:
        filename (str): The name of the file to write
        content (str): The content to write
        
    Raises:
        PermissionError: If the file can't be written due to permissions
        IOError: For other I/O related errors
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(content)
            print(f"✅ Successfully wrote {len(content)} characters to '{filename}'")
    except PermissionError:
        raise PermissionError(f"❌ Error: Permission denied to write '{filename}'.")
    except IOError as e:
        raise IOError(f"❌ Error: Could not write file '{filename}': {e}")


def get_output_filename(input_filename):
    """
    Generate an output filename based on the input filename.
    
    Args:
        input_filename (str): The original filename
        
    Returns:
        str: The output filename with '_processed' suffix
    """
    base, ext = os.path.splitext(input_filename)
    return f"{base}_processed{ext}"


def main():
    """
    Main function to orchestrate the file processing.
    """
    print("🖋️  File Read & Write Challenge")
    print("=" * 40)
    
    # Get filename from user
    filename = input("📁 Enter the filename to process: ").strip()
    
    if not filename:
        print("❌ Error: No filename provided.")
        return
    
    try:
        # Read the file
        content = read_file(filename)
        
        # Modify the content
        print("🔧 Processing content...")
        modified_content = modify_content(content)
        
        # Generate output filename
        output_filename = get_output_filename(filename)
        
        # Write the modified content
        write_file(output_filename, modified_content)
        
        print(f"\n🎉 Success! Processed file saved as: {output_filename}")
        
        # Ask if user wants to see the result
        show_result = input("\n👀 Would you like to see the processed content? (y/n): ").strip().lower()
        if show_result == 'y':
            print("\n" + "=" * 50)
            print("PROCESSED CONTENT:")
            print("=" * 50)
            print(modified_content)
            
    except (FileNotFoundError, PermissionError, IOError) as e:
        print(f"\n{e}")
    except KeyboardInterrupt:
        print("\n\n⚠️  Operation cancelled by user.")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")


if __name__ == "__main__":
    main()
