# FCFS 
processes = ['A', 'B', 'C']
burst_time = [6, 4, 8]

n = len(processes)

waiting_time = [0] * ntr
turnaround_time = [0] * n


for i in range(1, n):
    waiting_time[i] = waiting_time[i-1] + burst_time[i-1]


for i in range(n):
    turnaround_time[i] = waiting_time[i] + burst_time[i]


print("Process\tBT\tWT\tTAT")
for i in range(n):
    print(f"{processes[i]}\t{burst_time[i]}\t{waiting_time[i]}\t{turnaround_time[i]}")


# avg_wt = sum(waiting_time) / n
# avg_tat = sum(turnaround_time) / n

# print("\nAverage Waiting Time =", avg_wt)
# print("Average Turnaround Time =", avg_tat)