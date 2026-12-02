def menuPrint():
    print("1) Display all product info")
    print("2) Search product by ID")
    print("3) Add product")
    print("4) Exit")


def productPrint(i_product):
    print(f"{productList[i_product][0]:<6}", end="")
    print(f"{productList[i_product][1]:<10}", end="")
    print(f"{productList[i_product][2]:<10}", end="")
    print(f"{productList[i_product][3]:<20}", end="")
    print()


def titleProduct():
    print(f"{'ProID':<6}", end="")
    print(f"{'ProName':<10}", end="")
    print(f"{'Qty':<10}", end="")
    print(f"{'Price/unit':<20}", end="")
    print()


def productPrintAll():
    titleProduct()
    for i in range(0, len(productList)):
        productPrint(i)


def addList():
    productName = input("Product Name -> ")
    productQuan = int(input("Product Quantity -> "))
    productUnit = int(input("Product Cost per unit -> "))
    productDetail = [
        productList[len(productList) - 1][0] + 1,
        productName,
        productQuan,
        productUnit,
    ]
    productList.append(productDetail)
    print("Product added successfully.")


def searchList(searchID):
    i_search = searchID - 1000
    if i_search - 1 in range(len(productList)):
        titleProduct()
        productPrint(i_search - 1)
    else:
        print("Product not found.")


def menuSelector(choice):
    if choice not in range(1, 5):
        print("Unknown command. Try again")
    if choice == 1:
        productPrintAll()
    if choice == 2:
        searchList(int(input("Search productID -> ")))
    if choice == 3:
        addList()
    if choice == 4:
        return 1
    input("Press any key..")
    return 0


productList = [
    [1001, "pen", 100, 10],
    [1002, "book", 200, 20],
    [1003, "glass", 50, 25],
    [1004, "eraser", 200, 10],
]

while True:
    print("\033[2J\033[H", end="", flush=True)
    menuPrint()
    if menuSelector(int(input("Select operation by press 1-4 : "))) == 1:
        exit()
