def main():
    db_name = input().strip()
    global_init(db_name)
    db_sess = create_session()
    for user in db_sess.query(User).filter(User.age < 18).all():
        print(user, f"{user.age} years")


if __name__ == "__main__":
    main()