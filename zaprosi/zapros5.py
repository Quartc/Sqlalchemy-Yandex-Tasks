def main():
    db_name = input().strip()
    global_init(db_name)
    db_sess = create_session()
    for job in db_sess.query().filter(Jobs.work_size < 20, Jobs.is_finished == 0).all():
        print("<job>", job)


if __name__ == "__main__":
    main()