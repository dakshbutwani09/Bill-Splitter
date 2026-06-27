
    print("Welcome to the Bill Splitter App!")
            bill_amount = float(input("Enter total bill amount: "))
            num_people = int(input("Enter number of people: "))
            tip_percentage = float(input("Enter tip percentage (0/5/10/15/20): "))
            
            # Calculations
            tip_amount = bill_amount * (tip_percentage / 100)
            total_bill = bill_amount + tip_amount
            per_person = total_bill / num_people
            
            # Display results with ₹ symbol and 2 decimal places
            print(f"\nTip Amount: ₹{tip_amount:.2f}")
            print(f"Total Bill (with Tip): ₹{total_bill:.2f}")
            print(f"Each person should pay: ₹{per_person:.2f}\n")
            
        except ValueError:
            print("\nInvalid input. Please enter numbers only.\n")
            continue
            
        calc_another = input("Would you like to calculate another bill? (y/n): ")
        
        if calc_another.lower() == 'y':
            print("...\n")
        else:
            break

if __name__ == "__main__":
    bill_splitter())