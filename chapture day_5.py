
def make_job(company, role, status="saved", ):
    return {
        "company": company,
        "role": role,
        "status": status
    }


def count_status(jobs, status):
    count = 0

    for job in jobs:
        if job["status"] == status:
            count = count + 1
    return count
        
def count_status(jobs, status):
    count = 0

    for job in jobs:
        if job["status"] == status:
            count = count + 1
    return count
        
def count_status(jobs, status):
    count = 0

    for job in jobs:
        if job["status"] == status:
            count = count + 1
    return count


def build_summary(jobs):
    print("Saved:", count_status(jobs, "saved"))
    print("Applied:", count_status(jobs, "applied"))
    print("Default:", count_status(jobs, "default"))


job1 = make_job("Google", "Developer")
job2 = make_job("Microsoft", "Python Developer")
job3 = make_job("Amazon", "backend Developer", "applied")
job4 = make_job("flips", "Flutter Developer", "default")
job5 = make_job("daraz", "Frontend Developer", "default")

jobs = [job1, job2, job3, job4 , job5]

build_summary(jobs)
