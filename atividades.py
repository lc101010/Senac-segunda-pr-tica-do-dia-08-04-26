def main():
    try:
        n = int(input())
        r = int(input())
        p = int(input())
    except:
        return

    total = n
    pessoas_do_dia = n
    dias = 0

    while total < p:
        dias += 1

        novas_pessoas = pessoas_do_dia * r
        total += novas_pessoas

        pessoas_do_dia = novas_pessoas

    print(dias)


if __name__ == "__main__":
    main()