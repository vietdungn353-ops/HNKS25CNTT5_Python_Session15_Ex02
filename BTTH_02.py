atm_vault_balance = 50000000
user_account_balance = 10000000

def display_balances():
    print(f'''
        --- SỐ DƯ TÀI KHOẢN ---
        Tài khoản của bạn: {user_account_balance:,} VND
        (Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND
        ''')

def deposit_money():
    global atm_vault_balance, user_account_balance
    print("--- NẠP TIỀN ---")
    amount = input("Hãy nhập số tiền muốn nạp: ")
    if amount.isdigit():
        amount = int(amount)
        if amount == 0:
            print("Số tiền nạp phải lớn hơn 0")
            return
        atm_vault_balance += amount
        user_account_balance += amount
        print(f"Giao dịch thành công! Số dư tài khoản hiên tại: {user_account_balance:,}")
    else:
        print("Dữ liệu không hợp lệ")

def check_withdrawal_rules(amount):
    global atm_vault_balance, user_account_balance
    local_fee = 1100
    if amount + local_fee > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    elif amount + local_fee > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    else:
        return "OK", local_fee
    
def execute_withdrawal():
    global atm_vault_balance, user_account_balance
    withdraw_money = input("Hãy nhập số tiền muốn rút: ")
    if withdraw_money.isdigit():
        withdraw_money = int(withdraw_money)
        if withdraw_money == 0:
            print("Số tiền rút phải lớn hơn 0")
            return
        check_status = check_withdrawal_rules(withdraw_money)
        if check_status == "INSUFFICIENT_FUNDS":
            print("Giao dịch thất bại: Tài khoản quý khách không đủ tiền.")
            return
        elif check_status == "ATM_OUT_OF_CASH":
            print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
            return
        else:
            local_fee = check_status[1]
            user_account_balance -= (withdraw_money + local_fee)
            atm_vault_balance -= (withdraw_money + local_fee)
            print("Giao dich đang xử lý...")
            print(f"Phí giao dịch: {local_fee:,} VND")
            print(f"Bạn đã rút thành công: {withdraw_money:,}")
            print(f"Số dư tài khoản: {user_account_balance:,} VND")
            return
    else:
        print("Dữ liệu không hợp lệ")

def main():
    while True:
        choice = input('''
                ============= SMART ATM =============
                1. Xem số dư
                2. Nạp tiền
                3. Rút tiền
                4. Kết thúc giao dịch
                =====================================
                Vui lòng chọn giao dịch (1-4): ''')
        match choice:
            case "1":
                display_balances()
            case "2":
                deposit_money()
            case "3":
                execute_withdrawal()
            case "4":
                print("Kết thúc chương trình")
                break
            case _:
                print("Hãy nhập lựa chọn từ 1-4")
main()