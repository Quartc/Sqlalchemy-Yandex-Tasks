def main():
    db_name = input().strip()
    global_init(db_name)
    db_sess = create_session()
    for user in db_sess.query(User).filter(User.address == "module_1", User.speciality.notilike("%engineer%"), User.position.notilike("%engineer%")).all():
        print(user)


if __name__ == "__main__":
    main()