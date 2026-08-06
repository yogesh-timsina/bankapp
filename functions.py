def findAccountbyAccountNumber(acc_number):
    for account in all_accounts:
        if account.account_number == acc_number:
            return account
    raise AccountNumberNotFoundError('Account not found. Account number does not match.')