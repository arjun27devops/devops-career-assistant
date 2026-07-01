from services.job_service import JobService


def main():
    print("=" * 50)
    print("DevOps Career Assistant")
    print("=" * 50)

    service = JobService()
    jobs = service.get_jobs()

    print(f"\nFound {len(jobs)} jobs:\n")

    for index, job in enumerate(jobs, start=1):
        print(f"{index}. {job['title']}")
        print(f"   Company : {job['company']}")
        print(f"   Location: {job['location']}\n")


if __name__ == "__main__":
    main()
