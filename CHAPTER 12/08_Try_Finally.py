def main():
    try:
        a = int(input("Enter A Number : "))
        print(a)
        return

    except Exception as e:
            print("Enter Valid Number") 
            return 

    finally:
        print("Hey I am Finally")    

main()        