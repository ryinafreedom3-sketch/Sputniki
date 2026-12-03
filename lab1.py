import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['axes.xmargin'] = 0 # убираем пустое место по краям оси x

# формируем и рисуем массив равномерного распределения чисел:
min_limit_uniform = 9 # минимальный предел
max_limit_uniform = 11 # максимальный предел
N = 300 # длина массива
massive_uniform = np.random.uniform(min_limit_uniform,max_limit_uniform,N)
# рисуем полученный массив
plt.figure(1)
plt.plot(massive_uniform)
plt.grid("on") #сетка на графике

# формируем и рисуем массив с синусоидальным сигналом:
ampl1 = 1 # амплитуда 1 сигнала
ampl2 = 1 # амплитуда 2 сигнала
ampl3 = 1 # амплитуда 3 сигнала
ampl4 = 9 # амплитуда 4 сигнала
ampl5 = 6 # амплитуда 5 сигнала
f1 = 1 # частота 1 сигнала
f2 = 5 # частота 2 сигнала
f3 = 6 # частота 3 сигнала
f4 = 4 # частота 4 сигнала
f5 = 2 # частота 5 сигнала
min_limit_x = 0 # наименьшее значение оси x
max_limit_x = 2*np.pi # наибольшее значение оси x
N = 300 # длина массива
x = np.linspace(min_limit_x, max_limit_x, N) # создаём ось
massive_sin = ampl1*np.sin(f1*x) + ampl2*np.sin(f2*x) + ampl3*np.sin(f3*x) + ampl4*np.sin(f4*x) + ampl5*np.sin(f5*x)
# рисуем полученный массив
plt.figure(2)
plt.plot(massive_sin)
plt.grid("on") #сетка на графике

# формируем и рисуем аддитивную смесь сигнала и шума:
massive_add = massive_sin + massive_uniform
# рисуем полученный массив
plt.figure(3)
plt.plot(massive_add)
plt.grid("on") #сетка на графике

# формируем и рисуем мультипликативную смесь сигнала и шума:
massive_mult = massive_sin * massive_uniform
# рисуем полученный массив
plt.figure(4)
plt.plot(massive_mult)
plt.grid("on") #сетка на графике

# считаем спектры (прямое преобразование Фурье), fftshift переносит нулевую частоту в центр:
spectrum_add = np.fft.fftshift(np.fft.fft(massive_add))
spectrum_sin = np.fft.fftshift(np.fft.fft(massive_sin))
spectrum_uniform = np.fft.fftshift(np.fft.fft(massive_uniform))
# ось спектра - номера гармоник от -N/2 до N/2
harmonic = np.arange(-N//2, N//2)
# рисуем модули полученных спектров
plt.figure(5)
plt.plot(harmonic, abs(spectrum_add))
plt.xlabel("Номер гармоники")
plt.ylabel("Модуль спектра")
plt.grid("on") #сетка на графике

plt.figure(6)
plt.plot(harmonic, abs(spectrum_sin))
plt.xlabel("Номер гармоники")
plt.ylabel("Модуль спектра")
plt.grid("on") #сетка на графике

plt.figure(7)
plt.plot(harmonic, abs(spectrum_uniform))
plt.xlabel("Номер гармоники")
plt.ylabel("Модуль спектра")
plt.grid("on") #сетка на графике

# считаем обратное преобразование Фурье из полученных спектров (сначала ifftshift возвращает порядок отсчётов):
back_add = np.fft.ifft(np.fft.ifftshift(spectrum_add)).real
back_sin = np.fft.ifft(np.fft.ifftshift(spectrum_sin)).real
back_uniform = np.fft.ifft(np.fft.ifftshift(spectrum_uniform)).real
# рисуем полученные массивы
plt.figure(8)
plt.plot(back_add)
plt.grid("on") #сетка на графике

plt.figure(9)
plt.plot(back_sin)
plt.grid("on") #сетка на графике

plt.figure(10)
plt.plot(back_uniform)
plt.grid("on") #сетка на графике

plt.show() # показать все окна с графиками
