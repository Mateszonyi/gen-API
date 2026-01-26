def szuleteskinyer():
    szuletesek = []
    with open('astronauts.csv', 'r', encoding='utf-8') as forrasfajl:
        next(forrasfajl)
        for sor in forrasfajl:
            adatok = sor.strip().split(',')
            szuletes = (adatok[4])
            szuletesek.append(szuletes)
    return szuletesek


def honapkinyer(szuletesek):
    honap_db = {}

    for datum in szuletesek:
        reszek = datum.split('/')
        honap = int(reszek[0])

        if honap in honap_db:
            honap_db[honap] += 1
        else:
            honap_db[honap] = 1
    return honap_db


def main():

    szuletesek = szuleteskinyer()
    honap_db = honapkinyer(szuletesek)

    osszes = sum(honap_db.values())
    honap_szazalek = []

    for honap, db in honap_db.items():
        szazalek = db / osszes * 100
        honap_szazalek.append((honap,szazalek))

    honap_szazalek.sort(key=lambda x: x[1], reverse=True)

    top3 = honap_szazalek[:3]

    for honap, szazalek in top3:
        print(f'{honap}. hónap: {szazalek:.1f}%')

main()