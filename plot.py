import matplotlib.pyplot as plt

fps = [3, 6, 12, 24]
cpu = [20, 28, 43, 60] 

plt.plot(fps, cpu, marker='o')
plt.xlabel("FPS")
plt.ylabel("CPU Usage (%)")
plt.title("CPU Usage vs FPS")
plt.grid()
plt.savefig("cpu_vs_fps.png")