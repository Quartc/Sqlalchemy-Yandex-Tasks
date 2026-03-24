def main():
    db_name = input().strip()
    global_init(db_name)
    db_sess = create_session()
    jobsize = []
    for job in db_sess.query(Jobs).all():
        jobsize.append((job.collaborators + f", {job.team_leader}"))
    sp = []
    biggest = 0
    for cal in jobsize:
        s = list(map(int, cal.split(',')))
        ld = s[-1]
        if biggest == len(s):
            for i in s:
                if i not in sp:
                    sp.append(ld)
        elif biggest < len(s):
            sp = []
            biggest = len(s)
            for i in s:
                sp.append(ld)
    for user in db_sess.query(User).filter(User.id.in_(sp)):
        print(user.name, user.surname)
            
            
if __name__ == "__main__":
    main()