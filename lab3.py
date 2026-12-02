import numpy as np
import matplotlib.pyplot as plt

Rz = 6371.21 # средний радиус Земли, км
beta_min = 25*np.pi/180 # минимальный угол места, рад (25 градусов)
N = 256 # длина массива
V = np.linspace(-2*np.pi, 2*np.pi, N) # истинная аномалия

# ---------- Домашнее задание: круговая, параболические, гиперболическая орбиты ----------

# параметры орбит бригады 5
p1 = 2*Rz # фокальный параметр, км
e1 = 0 # эксцентриситет
p2 = 3*Rz
e2 = 1
p3 = 3*Rz
e3 = 3
p4 = 1*Rz
e4 = 1

# траектории по формуле 1.1
r1 = p1/(1+e1*np.cos(V))
r2 = p2/(1+e2*np.cos(V))
r3 = p3/(1+e3*np.cos(V))
r4 = p4/(1+e4*np.cos(V))

# рисуем орбиты на одном рисунке
plt.figure()
plt.polar(V, r1, label="круговая, p = 2Rз, e = 0")
plt.polar(V, r2, label="параболическая, p = 3Rз, e = 1")
plt.polar(V, r3, label="гиперболическая, p = 3Rз, e = 3")
plt.polar(V, r4, label="параболическая, p = Rз, e = 1")
plt.ylim(0, 100000) # приближаем орбиты
plt.title("Круговая, параболические и гиперболическая орбиты, r в км")
plt.legend(loc="upper left", bbox_to_anchor=(0.9, 1.1))
plt.grid("on") #сетка на графике

# высота полёта в перигее по формуле 1.2: h = p/(1+e) - Rз
h_per1 = p1/(1+e1) - Rz
h_per2 = p2/(1+e2) - Rz
h_per3 = p3/(1+e3) - Rz
h_per4 = p4/(1+e4) - Rz
print("Высота в перигее, км:", h_per1, h_per2, h_per3, h_per4)

# зависимость размера ЗР от высоты по формуле 1.8, берём 10 значений высоты
h = np.linspace(0, 40000, 10) # высота полёта, км
theta = np.arccos(Rz/(Rz+h)*np.cos(beta_min)) - beta_min # размер ЗР, рад
theta = theta*180/np.pi # размер ЗР, град
plt.figure()
plt.plot(h, theta, "o-")
plt.title("Зависимость размера ЗР от высоты полёта (βmin = 25°)")
plt.xlabel("Высота полёта h, км")
plt.ylabel("Угловой размер ЗР θ, град")
plt.grid("on") #сетка на графике

# ---------- Лабораторное задание: эллиптические орбиты ----------

# параметры эллиптических орбит бригады 5
p1 = 5*Rz
e1 = 0.9
p2 = 5*Rz
e2 = 0.5
p3 = 5*Rz
e3 = 0.15
p4 = 5*Rz
e4 = 0.3

# траектории по формуле 1.1
r1 = p1/(1+e1*np.cos(V))
r2 = p2/(1+e2*np.cos(V))
r3 = p3/(1+e3*np.cos(V))
r4 = p4/(1+e4*np.cos(V))

# рисуем эллиптические орбиты на одном рисунке
plt.figure()
plt.polar(V, r1, label="e = 0.9")
plt.polar(V, r2, label="e = 0.5")
plt.polar(V, r3, label="e = 0.15")
plt.polar(V, r4, label="e = 0.3")
plt.title("Эллиптические орбиты (p = 5Rз), r в км")
plt.legend(loc="upper left", bbox_to_anchor=(0.9, 1.1))
plt.grid("on") #сетка на графике

# высота полёта в перигее и апогее по формулам 1.2 и 1.3
h_per1 = p1/(1+e1) - Rz
h_apo1 = p1/(1-e1) - Rz
h_per2 = p2/(1+e2) - Rz
h_apo2 = p2/(1-e2) - Rz
h_per3 = p3/(1+e3) - Rz
h_apo3 = p3/(1-e3) - Rz
h_per4 = p4/(1+e4) - Rz
h_apo4 = p4/(1-e4) - Rz

# по 10 значений высоты между перигеем и апогеем
h1 = np.linspace(h_per1, h_apo1, 10)
h2 = np.linspace(h_per2, h_apo2, 10)
h3 = np.linspace(h_per3, h_apo3, 10)
h4 = np.linspace(h_per4, h_apo4, 10)

# размер ЗР по формуле 1.8 (в радианах), затем переводим в градусы
theta1 = (np.arccos(Rz/(Rz+h1)*np.cos(beta_min)) - beta_min)*180/np.pi
theta2 = (np.arccos(Rz/(Rz+h2)*np.cos(beta_min)) - beta_min)*180/np.pi
theta3 = (np.arccos(Rz/(Rz+h3)*np.cos(beta_min)) - beta_min)*180/np.pi
theta4 = (np.arccos(Rz/(Rz+h4)*np.cos(beta_min)) - beta_min)*180/np.pi

# рисуем семейство зависимостей размера ЗР от высоты
plt.figure()
plt.plot(h1, theta1, "o-", label="e = 0.9")
plt.plot(h2, theta2, "o-", label="e = 0.5")
plt.plot(h3, theta3, "o-", label="e = 0.15")
plt.plot(h4, theta4, "o-", label="e = 0.3")
plt.title("Зависимость размера ЗР от высоты полёта (βmin = 25°)")
plt.xlabel("Высота полёта h, км")
plt.ylabel("Угловой размер ЗР θ, град")
plt.legend()
plt.grid("on") #сетка на графике
