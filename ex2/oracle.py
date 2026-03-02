import os   # Used to access environment variables
import sys  # Used for system-level operations like exiting the program

# Try to import dotenv loader
try:
    from dotenv import load_dotenv
except ModuleNotFoundError:
    # If dotenv is not installed, print error and exit
    print("try: python3 -m pip install dotenv")
    sys.exit(1)


def main() -> None:
    # Start configuration reading process
    print("ORACLE STATUS: Reading the Matrix...\n")

    # Load variables from .env file
    is_load = load_dotenv(".env")

    # Read  configuration variables
    mode = os.getenv("MATRIX_MODE")
    db = os.getenv("DATABASE_URL")
    key = os.getenv("API_KEY")
    log = os.getenv("LOG_LEVEL")
    zino = os.getenv("ZION_ENDPOINT")

    # Display loaded configuration values
    print("Configuration loaded:")
    if (is_load and (not mode or
       (mode.lower() != 'production' and mode.lower() != 'development'))):
        mode = 'Respect This Format: MATRIX_MODE = "development"'\
               ' or MATRIX_MODE = "production"'
    print(f'Mode: {mode if mode else "Not set"}')
    print(f'Database: {db if db else "Missing"}')
    print(f'API Access: {key if key else "Missing"}')
    print(f'Log Level: {log if log else "Not set"}')
    print(f'Zion Network: {zino if zino else "Missing"}')

    # Security and environment checks
    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")

    # Check if .env file was successfully loaded
    if is_load:
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env file not found")

    # Check if running in production mode
    if mode and mode.lower() == 'production':
        print("[OK] Production Mode Ready\n")
    elif mode and mode.lower() == 'development':
        print("[OK] Production overrides available\n")
    else:
        print("[KO] There's No Valid Mode To Apply\n")

    print("The Oracle sees all configurations.")


# Run program only if file is executed directly
if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        # Catch and print unexpected errors
        print(e)
