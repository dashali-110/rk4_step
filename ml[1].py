# روش رانگ-کوتا مرتبه چهار (RK4) برای معادله y'' = f(x, y, y')

def f(x, y, yp):
    # اینجا معادله y'' را بنویس
    # مثال فرضی: y'' = x + y + yp
    return x + y + yp

def rk4(x, y, yp, h):
    # محاسبه k1
    k1y = h * yp
    k1yp = h * f(x, y, yp)

    # محاسبه k2
    k2y = h * (yp + k1yp/2)
    k2yp = h * f(x + h/2, y + k1y/2, yp + k1yp/2)

    # محاسبه k3
    k3y = h * (yp + k2yp/2)
    k3yp = h * f(x + h/2, y + k2y/2, yp + k2yp/2)

    # محاسبه k4
    k4y = h * (yp + k3yp)
    k4yp = h * f(x + h, y + k3y, yp + k3yp)

    # ترکیب kها برای بدست آوردن y و y'
    y_next = y + (k1y + 2*k2y + 2*k3y + k4y)/6
    yp_next = yp + (k1yp + 2*k2yp + 2*k3yp + k4yp)/6

    return y_next, yp_next

# شرایط اولیه
x = 0      # نقطه شروع
y = 1      # مقدار اولیه y(0)
yp = 0     # مقدار اولیه y'(0)
h = 0.1    # گام

print(f"x={x:.1f}, y={y:.6f}, y'={yp:.6f}")

# چهار مرحله محاسبه
for i in range(4):
    y, yp = rk4(x, y, yp, h)
    x += h
    print(f"x={x:.1f}, y={y:.6f}, y'={yp:.6f}")