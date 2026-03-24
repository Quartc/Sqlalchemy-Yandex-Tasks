def main():
    db_name = input().strip()
    global_init(db_name)
    db_sess = create_session()
    for user in db_sess.query(User).filter(User.age < 21).filter(User.address == 'module_1').all():
        user.address = 'module_3'


if __name__ == "__main__":
    main()