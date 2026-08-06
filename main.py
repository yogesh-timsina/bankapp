while True:
    print('Welcome to Bank Application')
    print('1. Create Account')
    print('2. Deposit Amount')
    print('3. Withdraw Amount')
    print('4. User Details')
    print('5. Exit')
    
    choice = int(input('Enter your choice: '))

    # Create Account
    if choice == 1:
        yes_no = input('Do you really want to create account? (yes/no): ').lower()
        if yes_no == 'yes':
            print('\n-------- Create Account --------')
            print('-'*45)
            # Input User Details
            name = input('Enter account holder name: ')
            initial_balance = float(input('Enter initial balance: '))
            job = input('Enter your job position: ')
            phone = input('Enter your phone number: ')

            # Store User Details
            if initial_balance > 100:
                b = Bank(name, initial_balance, job, phone)
                all_accounts.append(b)
                print(f'Account created with name {name} with A/C no. {b.account_number}.')
            else:
                print('Initial deposit balance must be more than Rs.100.')
        else:
            print('Continue with your transaction.')
        
        print('\n')

    # Deposit Balance
    elif choice == 2:
        print('\n-------- Deposit Amount --------')
        yes_no = input('Do you really want to deposit amount? (yes/no): ').lower()
        if yes_no == 'yes':
            acc_number = input('Enter your account number: ')
            try:
                find_acc = findAccountbyAccountNumber(acc_number)
                
                if find_acc:
                    amount = int(input('Enter your deposit balance: '))
                    find_acc.depositAmount(amount)
                    
            except DepositAmountError as de:
                print(de)
            except AccountNumberNotFoundError as ane:
                print(ane)
        else:
            print('Continue with your transaction.')
        print('\n')

    # Withdraw Balance
    elif choice == 3:
        print('\n-------- Withdraw Amount --------')
        yes_no = input('Do you really want to withdraw amount? (yes/no): ').lower()
        if yes_no == 'yes':
            acc_number = input('Enter your account number: ')
            try:
                find_acc = findAccountbyAccountNumber(acc_number)
                
                if find_acc:
                    amount = int(input('Enter your withdraw balance: '))
                    find_acc.withdrawAmount(amount)
            except AccountNumberNotFoundError as ane:
                print(ane)
            except WithdrawAmountError as we:
                print(we)
        else:
            print('Continue with your transaction.')
        print('\n')
        
    elif choice == 4:
        print('\n-------- Your Details --------')
        yes_no = input('Do you really want to withdraw amount? (yes/no): ').lower()
        if yes_no == 'yes':
            acc_number = input('Enter your account number: ')
            try:
                find_acc = findAccountbyAccountNumber(acc_number)
                
                if find_acc:
                    find_acc.userDetails()
            except AccountNumberNotFoundError as ane:
                print(ane)
        else:
            print('Continue with your transaction.')
            
        print('\n')
    elif choice == 5:
        print('Thank You for choosing us.')
        break
    else:
        print('Invalid Option. Try again.')