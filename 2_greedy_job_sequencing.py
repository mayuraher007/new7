# Program: Job Sequencing with Deadlines using Greedy Method

# Structure for a Job
class Job:
    def __init__(self, job_id, deadline, profit):
        self.job_id = job_id
        self.deadline = deadline
        self.profit = profit

# Function to perform job sequencing
def job_sequencing(jobs):
    # Step 1: Sort jobs in decreasing order of profit
    jobs.sort(key=lambda x: x.profit, reverse=True)

    n = len(jobs)
    result = [False] * n  # To keep track of free time slots
    job_order = ['-1'] * n  # To store result (sequence of jobs)

    # Step 2: Iterate through all given jobs
    for i in range(n):
        # Find a free slot for this job before its deadline
        for j in range(min(n, jobs[i].deadline) - 1, -1, -1):
            if not result[j]:  # If slot is free
                result[j] = True
                job_order[j] = jobs[i].job_id
                break  # Move to next job once placed

    # Step 3: Display the job sequence
    print("Job sequence to maximize profit:")
    for job in job_order:
        if job != '-1':
            print(job, end=" ")

# ---- Main Program ----
if __name__ == '__main__':
    # Step 4: Input number of jobs
    n = int(input("Enter number of jobs: "))

    jobs = []
    for i in range(n):
        job_id = input(f"Enter Job ID for job {i+1}: ")
        deadline = int(input(f"Enter Deadline for job {i+1}: "))
        profit = int(input(f"Enter Profit for job {i+1}: "))
        jobs.append(Job(job_id, deadline, profit))

    # Step 5: Call function
    job_sequencing(jobs)
