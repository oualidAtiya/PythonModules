import sys
import importlib.metadata


def main() -> None:
    if check_packages_exist():
        import pandas
        import requests
        import numpy
        import matplotlib.pyplot as plt
        print("\nAnalyzing Matrix data...")
        print("Processing 1000 data points...")
        data = requests.get("https://dummyjson.com/products?limit=0")
        if data.status_code != 200:
            print("Failed to fetch data")
            sys.exit(1)
        products = [
            {
                'id': product['id'],
                'title': product['title'],
                'price': product['price'] + numpy.random.randint(0, 10)
            }
            for product in data.json()['products']
        ]

        df = pandas.DataFrame(products)
        print("Generating visualization...")
        plt.figure()
        plt.plot(df['id'], df['price'])
        plt.title("Matrix Product Prices")
        plt.xlabel("Product ID")
        plt.ylabel("Price")
        plt.savefig("image.png")
        print("\nAnalysis complete!")
        print("Results saved to: image.png")
    else:
        sys.exit(1)


def check_packages_exist() -> bool:
    print("\nLOADING STATUS: Loading programs...\n")
    exist = True
    try:
        print("Checking dependencies:")
        packages = [{'pandas': 'Data manipulation ready'},
                    {'requests': 'Network access ready'},
                    {'matplotlib': 'Visualization ready'},
                    {'numpy': 'Numerical computation ready'}]
        for p in packages:
            [(name, msg)] = p.items()
            try:
                version = importlib.metadata.version(name)
                print(f"[OK] {name} ({version}) - {msg}")
            except importlib.metadata.PackageNotFoundError:
                exist = False
                print(f"[ERROR] {name} - try: python3 -m pip install {name}")
    except Exception as e:
        print(e)
    return exist


if __name__ == '__main__':
    main()
