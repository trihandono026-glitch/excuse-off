def main():
    print("The 3 a.m. deploy passed staging because staging has no users. Production has users, a cron job, and a cache key I invented at 2 a.m. Rolled back. No further questions.")

if __name__ == "__main__":
    main()
