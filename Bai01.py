def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    print("Đã tính xong tổng tiền:", total)
    # Hàm đang kết thúc tại đây
    # Không có return nên không gán giá trị được
    return total

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
# Truyền tham số sai
# order_total = calculate_final_price(100000, 15000, 0.1)
order_total = calculate_final_price(100000, 0.1, 15000)


# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = order_total + 5000

print(f"Khách hàng cần thanh toán: {final_payment:,}")