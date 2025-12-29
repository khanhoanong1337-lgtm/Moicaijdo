import turtle
import tkinter as tk
import random

def ve_trai_tim():
    screen = turtle.Screen()
    screen.setup(width=1.0, height=1.0)
    screen.bgcolor("#FFF0F5") 
    
    t = turtle.Turtle()
    t.shape("arrow") 
    t.color("#FF1493") 
    t.speed(0) 
    t.width(5)

    # 1. Vẽ hình trái tim to
    t.penup()
    t.goto(0, -180)
    t.pendown()
    t.begin_fill()
    t.left(140)
    t.forward(200)
    for _ in range(200):
        t.right(1)
        t.forward(1.8)
    t.left(120)
    for _ in range(200):
        t.right(1)
        t.forward(1.8)
    t.forward(200)
    t.end_fill()
    
    # 2. Chữ "Yêu m!" màu ĐEN ở chính giữa lòng trái tim
    t.penup()
    t.goto(0, 55) # Tọa độ đã căn chỉnh lại cho chính giữa
    t.color("black")
    t.write("Yêu m!", align="center", font=("Arial", 22, "bold"))
    
    # 3. Dòng cảm ơn ở dưới cùng
    t.goto(0, -280) 
    t.color("#FF1493")
    t.write("Cảm ơn m đã đáp lại tình cảm của t", 
            align="center", font=("Arial", 12, "italic bold"))
    
    t.hideturtle()
    screen.mainloop()

def dong_y():
    root.destroy()
    ve_trai_tim()

def khong_dong_y():
    # Tăng khoảng cách nhảy ngẫu nhiên để nút chạy xa hơn nữa
    x = random.randint(-200, 200)
    y = random.randint(100, 500)
    btn_khong.place(x=175 + x, y=y) # 175 là trung tâm màn hình ngang 350

# Giao diện chính
root = tk.Tk()
root.title("Gửi người tớ thích")
root.geometry("350x650")

label = tk.Label(root, text="T thích m,\nđồng ý làm người yêu t nhá?", 
                 font=("Arial", 14, "bold"), pady=60)
label.pack()

# Nút Đồng ý
btn_co = tk.Button(root, text="Đồng ý <3", command=dong_y, 
                   width=15, height=2, bg="#FFC0CB", font=("Arial", 11, "bold"))
btn_co.pack(pady=15)

# Nút Không (Chạy trốn xa hơn)
btn_khong = tk.Button(root, text="Không", command=khong_dong_y,
                      width=15, height=2, bg="#D3D3D3", font=("Arial", 11))
btn_khong.pack(pady=15)

root.mainloop()
