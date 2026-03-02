def main() -> None:
    # Import required built-in modules
    import sys      # Gives access to Python system information
    import site     # Used to get site-packages path
    import os       # Used to work with file paths

    # Check if we are inside a virtual environment
    # If sys.prefix is different from sys.base_prefix,
    # it means a virtual environment is active
    in_venv = sys.prefix != sys.base_prefix

    # Get the full path of the current Python executable
    current_python = sys.executable

    # Default virtual environment name
    venv_name = "None detected"

    if in_venv:
        # Message shown if virtual environment is active
        status = "Welcome to the construct\n"

        # Get the name of the virtual environment folder
        venv_name = os.path.basename(sys.prefix)

        # Get full path of the virtual environment
        venv_path = sys.prefix

        # Success message
        alert = "\nSUCCESS: You're in an isolated environment!\n"\
                "Safe to install packages without affecting\n"\
                "the global system.\n"

        # Show where packages will be installed
        bottom = f"Package installation path:\n{site.getsitepackages()[0]}"
    else:
        # Message shown if NOT in virtual environment
        status = "You're still plugged in\n"

        # Warning message
        alert = "\nWARNING: You're in the global environment!\n"\
                "The machines can see everything you install.\n"

        # Instructions to create and activate a virtual environment
        bottom = "To enter the construct, run:\n"\
                 "python3 -m venv matrix_env\n"\
                 "source matrix_env/bin/activate # On Unix\n"\
                 "matrix_env\n"\
                 "Scripts\n"\
                 "activate # On Windows\n\n"\
                 "Then run this program again."

    # Display information
    print("\nMATRIX STATUS:", status)
    print("Current Python:", current_python)
    print(f"Virtual Environment: {venv_name}")

    # Only show environment path if inside virtual environment
    if in_venv:
        print(f"Environment Path: {venv_path}")

    print(alert)
    print(bottom)


# Run the program only if this file is executed directly
if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        # Catch and print any unexpected errors
        print(e)
