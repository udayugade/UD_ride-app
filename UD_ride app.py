class UDRideApp:
    def __init__(self):
        self.personal_prices = {
            "sedan": 20,
            "hatchback": 15,
            "suv": 30
        }
        self.commercial_prices = {
            "hcv": 5000,
            "icv": 4500,
            "lmv": 2500,
            "pickup": 1000
        }

    def menu(self):
        while True:
            print("\nWelcome to UDrideapp")
            print("1. Personal")
            print("2. Commercial")
            print("3. Exit")

            choice = input("Enter the choice: ")

            if choice == "1":
                print("Personal")
                print("1. Sedan")
                print("2. Hatchback")
                print("3. SUV")

                v_choice = input("Enter the vehicle: ").lower()

                if v_choice == "sedan" or v_choice == "1":
                    distance = int(input("Enter km: "))
                    final_price = self.personal_prices["sedan"] * distance
                    print(f"This is the final price: ₹{final_price}")
                    self.payment_method(final_price)

                elif v_choice == "hatchback" or v_choice == "2":
                    distance = int(input("Enter km: "))
                    final_price = self.personal_prices["hatchback"] * distance
                    print(f"This is the final price: ₹{final_price}")
                    self.payment_method(final_price)

                elif v_choice == "suv" or v_choice == "3":
                    distance = int(input("Enter km: "))
                    final_price = self.personal_prices["suv"] * distance
                    print(f"This is the final price: ₹{final_price}")
                    self.payment_method(final_price)

                else:
                    print("Vehicle not available")

            elif choice == "2":
                print("Commercial")
                print("1. HCV")
                print("2. ICV")
                print("3. LMV")
                print("4. Pickup")

                v_choice = input("Enter the vehicle: ").lower()

                if v_choice == "hcv" or v_choice == "1":
                    final_price = self.commercial_prices["hcv"]
                    print(f"HCV fixed price: ₹{final_price}")
                    self.payment_method(final_price)

                elif v_choice == "icv" or v_choice == "2":
                    final_price = self.commercial_prices["icv"]
                    print(f"ICV fixed price: ₹{final_price}")
                    self.payment_method(final_price)

                elif v_choice == "lmv" or v_choice == "3":
                    final_price = self.commercial_prices["lmv"]
                    print(f"LMV fixed price: ₹{final_price}")
                    self.payment_method(final_price)

                elif v_choice == "pickup" or v_choice == "4":
                    final_price = self.commercial_prices["pickup"]
                    print(f"Pickup fixed price: ₹{final_price}")
                    self.payment_method(final_price)

                else:
                    print("Entered vehicle is not available")

            elif choice == "3":
                print("Thanks for visiting UDrideapp")
                break
            else:
                print("Invalid choice")
                return

    def payment_method(self, amount):
        print("\nChoose Payment Method")
        print("1. Cash")
        print("2. UPI")

        pay_choice = input("Enter your choice: ")

        if pay_choice == "1":
            print(f"Cash Payment Selected. Please pay ₹{amount} directly to the driver after the ride.")
        
        elif pay_choice == "2":
            upi_id = input("Enter your UPI ID (e.g., username@upi): ")
            print(f"Payment request of ₹{amount} sent to {upi_id}")
            
            confirm = input("Confirm payment? (yes/no): ").lower()
            if confirm == "yes":
                print("Payment Successful via UPI. Your ride is confirmed!")
            else:
                print("Payment Failed. Please try again or choose Cash.")
        
        else:
            print("Invalid payment choice")


app = UDRideApp()
app.menu()