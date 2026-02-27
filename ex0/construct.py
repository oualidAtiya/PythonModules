import sys
import site
import os


def main() -> None:
    in_venv = sys.prefix != sys.base_prefix
    current_python = sys.executable

    venv_name = "None detected"
    if in_venv:
        status = "Welcome to the construct\n"
        venv_name = os.path.basename(sys.prefix)
        venv_path = sys.prefix
        alert = "\nSUCCESS: You're in an isolated environment!\n"\
                "Safe to install packages without affecting\n"\
                "the global system.\n"
        bottom = f"Package installation path:\n{site.getsitepackages()[0]}"
    else:
        status = "You're still plugged in\n"
        alert = "\nWARNING: You're in the global environment!\n"\
                "The machines can see everything you install.\n"
        bottom = "To enter the construct, run:\n"\
                 "python -m venv matrix_env\n"\
                 "source matrix_env/bin/activate # On Unix\n"\
                 "matrix_env\n"\
                 "Scripts\n"\
                 "activate # On Windows\n\n"\
                 "Then run this program again."
    print("\nMATRIX STATUS:", status)
    print("Current Python:", current_python)
    print(f"Virtual Environment: {venv_name}")
    if in_venv:
        print(f"Environment Path: {venv_path}")
    print(alert)
    print(bottom)


if __name__ == '__main__':
    main()
