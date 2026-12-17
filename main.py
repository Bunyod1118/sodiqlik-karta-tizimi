from collections import deque

class BonusKarta:
    def __init__(self, ism, balans=0):
        self.ism = ism
        self.balans = balans

    def xarid(self, summa):
        bonus = summa * 0.01
        self.balans += bonus
        print(f"{self.ism}: +{bonus:.2f} bonus. Balans: {self.balans:.2f}")

class SilverKarta(BonusKarta):
    def xarid(self, summa):
        bonus = summa * 0.03
        self.balans += bonus
        print(f"{self.ism} (Silver): +{bonus:.2f} bonus. Balans: {self.balans:.2f}")

class GoldKarta(BonusKarta):
    def xarid(self, summa):
        bonus = summa * 0.05
        self.balans += bonus
        print(f"{self.ism} (Gold): +{bonus:.2f} bonus. Balans: {self.balans:.2f}")


class Labirint:
    def __init__(self, xarita):
        self.xarita = xarita
        self.qator = len(xarita)
        self.ustun = len(xarita[0])

    def topish(self):
        start = end = None
        for i in range(self.qator):
            for j in range(self.ustun):
                if self.xarita[i][j] == 'S':
                    start = (i, j)
                elif self.xarita[i][j] == 'E':
                    end = (i, j)

        if not start or not end:
            return None

        navbat = deque([(start, [start])])
        korilgan = {start}
        yonalish = [(-1,0), (1,0), (0,-1), (0,1)]

        while navbat:
            (x, y), yol = navbat.popleft()
            if (x, y) == end:
                return yol

            for dx, dy in yonalish:
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.qator and 0 <= ny < self.ustun:
                    if self.xarita[nx][ny] != 1 and (nx, ny) not in korilgan:
                        korilgan.add((nx, ny))
                        navbat.append(((nx, ny), yol + [(nx, ny)]))
        return None


def main():
    kartalar = [
        BonusKarta("Ali", 1000),
        SilverKarta("Vali", 2000),
        GoldKarta("Hasan", 3000)
    ]

    while True:
        print("\n1. Kartalar")
        print("2. Xarid")
        print("3. Labirint")
        print("0. Chiqish")
        tanlov = input("Tanlov: ")

        if tanlov == "1":
            for k in kartalar:
                print(k.ism, k.balans)

        elif tanlov == "2":
            idx = int(input("Karta (1/2/3): ")) - 1
            summa = float(input("Summa: "))
            kartalar[idx].xarid(summa)

        elif tanlov == "3":
            xarita = [
                ['S', 0, 1, 0, 0],
                [1, 0, 1, 0, 1],
                [0, 0, 0, 0, 0],
                [0, 1, 1, 1, 0],
                [0, 0, 0, 0, 'E']
            ]
            lab = Labirint(xarita)
            yol = lab.topish()
            if yol:
                print("Yo'l:", yol)
            else:
                print("Yo'l topilmadi")

        elif tanlov == "0":
            break

if __name__ == "__main__":
    main()