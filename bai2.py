#nguyên lý cộng
ao_somi = 5
ao_phong = 4 
tong_cach_chon = ao_somi * ao_phong  
print ("Tổng cách chọn cau 1 a là : ", tong_cach_chon)

sach_lich_su = 10
sach_khoa_hoc = 12
tong_cach_chon1 = sach_lich_su + sach_khoa_hoc
print ("Tong cach chon cau 1 b la : ", tong_cach_chon1)

#nguyen ly nhan 
chucai = 26
chuso = 10 
matkhau = 26*26*10
print ("So cach tao mat khau la :", matkhau)

caphe = 3  
banhngot = 4
cachchon = caphe * banhngot
print ("So cach chon banh va ca phe la : ", cachchon)


#nguyen ly bu tru1
tong_thanhvien = 40
bong_chuyen = 25 
cau_long = 18 
choi_cahai = 10
#so thanh vien choi it nhat 1 trong 2 mon 
a = 25+18-10
#so thanh vien khong choi mon nao 
b = 40-25-18+10
print ("so thanh vien choi it nhat 1 trong 2 mon : ", a)
print ("so thanh vien ko choi mon nao :", b)

#nguyen ly bu tru 2
tong_so_anh = 50
anh_conguoi = 30 
anh_dep = 20  
anh_coca2 = 10
#so anh co it nhat mot trong hai yeu to tren la
c = anh_conguoi + anh_dep - anh_coca2
print ("so anh co it nhat mot trong hai yeu to tren la :", c)


#fibonacci
def tinh_fibonacci(n):
    """
    Hàm tính số Fibonacci thứ n bằng phương pháp lặp.
    """
    if n <= 0:
        return 0  # F0 = 0
    elif n == 1:
        return 1  # F1 = 1
    else:
        a, b = 0, 1
        for i in range(2, n + 1):
            next_fib = a + b
            a = b
            b = next_fib
        return b
print(f"Fibonacci thứ 2 = {tinh_fibonacci(2)}") 
print(f"Fibonacci thứ 3 = {tinh_fibonacci(3)}") 
print(f"Fibonacci thứ 4 = {tinh_fibonacci(4)}") 
print(f"Fibonacci thứ 6 = {tinh_fibonacci(6)}")  