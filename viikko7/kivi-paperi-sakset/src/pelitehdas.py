from kps_parempi_tekoaly import KPSParempiTekoaly
from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly


def luo_peli(tyyppi: str):
    peliluokat = {
        "a": KPSPelaajaVsPelaaja,
        "b": KPSTekoaly,
        "c": KPSParempiTekoaly,
    }
    peliluokka = peliluokat.get(tyyppi)
    return None if peliluokka is None else peliluokka()
