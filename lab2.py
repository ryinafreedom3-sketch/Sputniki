import numpy as np
import matplotlib.pyplot as plt
# формируем и рисуем массив с одиночным синусоидальным сигналом:
ampl = 1 # амплитуда сигнала
f0 = 1 # частота сигнала
min_limit_x = 0 # наименьшее значение оси x
max_limit_x = 5 # наибольшее значение оси x
N = 300 # длина массива
# частота дискретизации, отсчётов в секунду
fd = N/max_limit_x
x = np.linspace(min_limit_x, max_limit_x, N) # создаём ось
massive_sin1 = ampl*np.sin(2*np.pi*f0*x)
# рисуем полученный массив
plt.figure()
plt.plot(x, massive_sin1)
plt.xlabel("Время, с")
plt.ylabel("Амплитуда")
plt.grid("on") #сетка на графике
# Приведение отчётов к частотам
M = 4*N
f_range = np.zeros(M)
for smp_ref in range(-int(M/2), int(M/2)):
    f_range[smp_ref] = (smp_ref / M)*fd
# выполняем прямое преобразование Фурье
# первый аргумент функции fft - массив с исходным сигналом
# второй аргумент функции fft - длина выходного массива спектра
fft_result = np.fft.fft(massive_sin1, M)/N
# полученный спектр - комплексный, график должен содержать только его модуль
# т.е. амплитудный спектр
mod_fftshift_result = abs(fft_result)
# рисуем полученный массив
plt.figure()
plt.plot(f_range, mod_fftshift_result)
plt.xlabel("Частота, Гц")
plt.ylabel("Модуль спектра")
plt.grid("on") #сетка на графике

# формируем и рисуем сумму синусоидальных сигналов:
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
massive_sin1 = ampl1*np.sin(2*np.pi*f1*x)
massive_sin2 = ampl2*np.sin(2*np.pi*f2*x)
massive_sin3 = ampl3*np.sin(2*np.pi*f3*x)
massive_sin4 = ampl4*np.sin(2*np.pi*f4*x)
massive_sin5 = ampl5*np.sin(2*np.pi*f5*x)
add_sig = massive_sin1 + massive_sin2 + massive_sin3 + massive_sin4 + massive_sin5
# рисуем полученный массив
plt.figure()
plt.plot(x, add_sig)
plt.xlabel("Время, с")
plt.ylabel("Амплитуда")
plt.grid("on") #сетка на графике
# выполняем прямое преобразование Фурье
fft_result = np.fft.fft(add_sig, M)/N
mod_fftshift_result = abs(fft_result)
# рисуем полученный массив
plt.figure()
plt.plot(f_range, mod_fftshift_result)
plt.xlabel("Частота, Гц")
plt.ylabel("Модуль спектра")
plt.grid("on") #сетка на графике

# формируем и рисуем аддитивную смесь суммы синусоидальных сигналов и шума:
min_limit_uniform = 9 # минимальный предел
max_limit_uniform = 11 # максимальный предел
massive_uniform = np.random.uniform(min_limit_uniform,max_limit_uniform,N)
add_smes = add_sig + massive_uniform
# рисуем полученный массив
plt.figure()
plt.plot(x, add_smes)
plt.xlabel("Время, с")
plt.ylabel("Амплитуда")
plt.grid("on") #сетка на графике
# выполняем прямое преобразование Фурье
fft_result = np.fft.fft(add_smes, M)/N
mod_fftshift_result = abs(fft_result)
# рисуем полученный массив
plt.figure()
plt.plot(f_range, mod_fftshift_result)
plt.xlabel("Частота, Гц")
plt.ylabel("Модуль спектра")
plt.grid("on") #сетка на графике

a4h = np.zeros(M)
# резонансная частота фильтра в Гц
freq_rez = 4
# полоса пропускания фильтра в Гц
polosa = 7
# нижняя граница полосы пропускания фильтра в Гц
min_a4h_freq = freq_rez - polosa/2
# верхняя граница полосы пропускания фильтра в Гц
max_a4h_freq = freq_rez + polosa/2
# в пределах полосы пропускания АЧХ фильтра пропускает сигнал без усиления
# за пределами полосы не пропускает вообще
for smp_ref in range(-int(M/2), int(M/2)):
    if (f_range[smp_ref] > min_a4h_freq):
        if (f_range[smp_ref] < max_a4h_freq):
            a4h[smp_ref] = 1
    if (f_range[smp_ref] < -min_a4h_freq):
        if (f_range[smp_ref] > -max_a4h_freq):
            a4h[smp_ref] = 1
# рисуем полученную АЧХ фильтра
plt.figure()
plt.plot(f_range, a4h)
plt.xlabel("Частота, Гц")
plt.ylabel("Коэффициент передачи")
plt.grid("on") #сетка на графике
filtered_add_smes_spektr = a4h*fft_result
filtered_add_smes = N*np.fft.ifft(filtered_add_smes_spektr)
# требуется взять количество отсчётов, равное количеству в исходном массиве:
invert_fft_mas_len = int(len(filtered_add_smes)*N/M)
# рисуем полученный массив
plt.figure()
plt.plot(x, filtered_add_smes[0:invert_fft_mas_len])
plt.xlabel("Время, с")
plt.ylabel("Амплитуда")
plt.grid("on") #сетка на графике
