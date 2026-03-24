def main():
    db_name = input().strip()
    global_init(db_name)
    db_sess = create_session()
    for user in db_sess.query(User).filter(
        User.position.like("%chief%")
    ).union(
        db_sess.query(User).filter(User.position.like("%middle%"))
    ).all():
        print(user, user.position)


if __name__ == "__main__":
    main()