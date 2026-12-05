# Cerita pendek untuk animasi AI.
from pathlib import Path

STORY = """Ikan yang Menghafal Nama

Subuh di pasar ikan: es pecah, lampu kuning, bau garam. Laras, 10 tahun, membawa ember biru retak. Ia ingin mendengar nama ayahnya disebut keras-keras. Rahmat tenggelam tiga tahun lalu, tak pernah ditemukan, dan tak lagi disebut di rumah.

Di bak penjual, ikan perak sebesar lengan membuka mulut. “Sardi. Aminah. Baco.” Pisau berhenti: itu nama orang-orang tenggelam. Penjual berteriak, “Lima ratus ribu!” Pembeli restoran mengangkatnya. Laras menawarkan gelang peraknya; ditolak.

Orang berebut. Bak terguling, es berhamburan, ikan melompat di lantai basah sambil menyebut nama makin cepat. Laras memeluknya—sisik menggores lengannya—lalu berlari melewati keranjang dan genangan ke dermaga, dikejar penjual.

Di ujung papan, ia melepaskannya tanpa mendengar “Rahmat”. Ikan berputar, menatapnya, lalu berbisik, “Laras.”

Ayahnya tak menyebut namanya sendiri saat tenggelam. Ia menyebut nama anaknya.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
