import sys  # Provides access to system-specific parameters and functions

# Try to import importlib module
try:
    import importlib  # Used for dynamic module importing
except ModuleNotFoundError as e:
    # If importlib is missing, print error and exit
    print(e)
    sys.exit(1)


def main() -> None:
    # First check if required packages exist
    if check_packages_exist():

        # Dynamically import required third-party libraries
        pandas = importlib.import_module('pandas')
        requests = importlib.import_module('requests')
        numpy = importlib.import_module('numpy')
        plt = importlib.import_module('matplotlib.pyplot')

        # Start analysis process
        print("\nAnalyzing Matrix data...")
        print("Processing 1000 data points...")

        # Fetch product data from external API
        data = requests.get("https://dummyjson.com/products?limit=1000")

        # Check if request was successful
        if data.status_code != 200:
            print("Failed to fetch data")
            sys.exit(1)

        # Create a list of product dictionaries
        # Add a small random value to each product price
        products = [
            {
                'id': product['id'],
                'title': product['title'],
                'price': product['price'] + numpy.random.randint(0, 10)
            }
            for product in data.json()['products']
        ]

        # Convert product list into a Pandas DataFrame
        df = pandas.DataFrame(products)

        print("Generating visualization...")

        # Create a new figure for plotting
        plt.figure()

        # Plot product ID vs price
        plt.plot(df['id'], df['price'])

        # Add labels and title to the graph
        plt.title("Matrix Product Prices")
        plt.xlabel("Product ID")
        plt.ylabel("Price")

        # Save the plot as an image file
        plt.savefig("matrix_analysis.png")

        print("\nAnalysis complete!")
        print("Results saved to: matrix_analysis.png")
    else:
        # Exit if required packages are missing
        print("try with pip:\n1) python3 -m pip install -r requirements.txt\n"
              "2) python3 loading.py")
        print("try with poetry:\n1) poetry install\n"
              "2) poetry run python3 loading.py")
        sys.exit(1)


def check_packages_exist() -> bool:
    # Import metadata module to check installed package versions
    import importlib.metadata

    print("\nLOADING STATUS: Loading programs...\n")

    exist = True  # Assume all packages exist

    try:
        print("Checking dependencies:")

        # List of required packages with status messages
        packages = [{'pandas': 'Data manipulation ready'},
                    {'requests': 'Network access ready'},
                    {'matplotlib': 'Visualization ready'},
                    {'numpy': 'Numerical computation ready'}]
        # Loop through each package and check if installed
        for p in packages:
            [(name, msg)] = p.items()
            try:
                # Get installed package version
                version = importlib.metadata.version(name)
                print(f"[OK] {name} ({version}) - {msg}")
            except importlib.metadata.PackageNotFoundError:
                # If package is missing
                exist = False
                print(f"[ERROR] {name}")

    except (Exception, KeyboardInterrupt) as e:
        # Catch unexpected errors
        print(e)
        sys.exit(1)

    # Return True if all packages exist
    return exist


# Run program only if file is executed directly
if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        # Catch any unexpected errors during execution
        print(e)
