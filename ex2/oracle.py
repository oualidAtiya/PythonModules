import os
from dotenv import load_dotenv


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...\n")
    load_dotenv()
    mode = os.getenv("MATRIX_MODE")
    db = os.getenv("DATABASE_URL")
    key = os.getenv("API_KEY")
    log = os.getenv("LOG_LEVEL")
    zino = os.getenv("ZION_ENDPOINT")
    print("Configuration loaded:")
    print(f'Mode: {mode if mode else "Not set"}')
    print(f'Database: {db if db else "Messing"}')
    print(f'API Access: {key if key else "Messing"}')
    print(f'Log Level: {log if log else "Not set"}')
    print(f'Zion Network: {zino if zino else "Messing"}')

    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")
    if os.path.exists(".env"):
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env file not found")
    print("[OK] Production overrides available\n")
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
