class Job:
    def __init__(self, job_id, deadline, profit):
        self.job_id = job_id
        self.deadline = deadline
        self.profit = profit

def job_sequencing(jobs):
    jobs.sort(key=lambda x: x.profit, reverse=True)
    n = len(jobs)
    result = [False] * n
    job_order = ['-1'] * n
    total_profit = 0

    for i in range(n):
        for j in range(min(n, jobs[i].deadline) - 1, -1, -1):
            if not result[j]:
                result[j] = True
                job_order[j] = jobs[i].job_id
                total_profit += jobs[i].profit
                break

    print("Job sequence to maximize profit:")
    for job in job_order:
        if job != '-1':
            print(job, end=" ")
    print("\nTotal Profit:", total_profit)

if __name__ == '__main__':
    n = int(input("Enter number of jobs: "))
    jobs = []
    for i in range(n):
        job_id = input(f"Enter Job ID for job {i+1}: ")
        deadline = int(input(f"Enter Deadline for job {i+1}: "))
        profit = int(input(f"Enter Profit for job {i+1}: "))
        jobs.append(Job(job_id, deadline, profit))
    job_sequencing(jobs)
