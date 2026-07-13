import unittest
from bank_account import BankAccount


class TestBankAccount(unittest.TestCase):

    # 1. Account starts with correct opening balance
    def test_opening_balance(self):
        account = BankAccount(500)
        self.assertEqual(account.balance, 500)

    # 2. Zero opening balance is allowed
    def test_zero_opening_balance(self):
        account = BankAccount(0)
        self.assertEqual(account.balance, 0)

    # 3. Negative opening balance raises ValueError
    def test_negative_opening_balance(self):
        with self.assertRaisesRegex(ValueError, "Opening balance cannot be negative."):
            BankAccount(-100)

    # 4. Valid deposit increases balance
    def test_valid_deposit(self):
        account = BankAccount(500)
        account.deposit(200)
        self.assertEqual(account.balance, 700)

    # 5. Zero deposit raises ValueError
    def test_zero_deposit(self):
        account = BankAccount(500)

        with self.assertRaisesRegex(ValueError, "Deposit must be greater than zero."):
            account.deposit(0)

    # 6. Negative deposit raises ValueError
    def test_negative_deposit(self):
        account = BankAccount(500)

        with self.assertRaisesRegex(ValueError, "Deposit must be greater than zero."):
            account.deposit(-100)

    # 7. Failed deposit does not change balance
    def test_failed_deposit_does_not_change_balance(self):
        account = BankAccount(500)

        with self.assertRaises(ValueError):
            account.deposit(-100)

        self.assertEqual(account.balance, 500)

    # 8. Valid withdrawal reduces balance
    def test_valid_withdrawal(self):
        account = BankAccount(500)
        account.withdraw(100)
        self.assertEqual(account.balance, 400)

    # 9. Withdrawal of full balance succeeds
    def test_withdraw_full_balance(self):
        account = BankAccount(500)
        account.withdraw(500)
        self.assertEqual(account.balance, 0)

    # 10. Withdrawal above balance raises ValueError
    def test_withdraw_more_than_balance(self):
        account = BankAccount(500)

        with self.assertRaisesRegex(ValueError, "Insufficient funds."):
            account.withdraw(600)

    # 11. Failed withdrawal does not change balance
    def test_failed_withdrawal_does_not_change_balance(self):
        account = BankAccount(500)

        with self.assertRaises(ValueError):
            account.withdraw(600)

        self.assertEqual(account.balance, 500)

    # 12. Zero withdrawal raises ValueError
    def test_zero_withdrawal(self):
        account = BankAccount(500)

        with self.assertRaisesRegex(ValueError, "Withdrawal must be greater than zero."):
            account.withdraw(0)

    # 13. Negative withdrawal raises ValueError
    def test_negative_withdrawal(self):
        account = BankAccount(500)

        with self.assertRaisesRegex(ValueError, "Withdrawal must be greater than zero."):
            account.withdraw(-100)


if __name__ == "__main__":
    unittest.main()