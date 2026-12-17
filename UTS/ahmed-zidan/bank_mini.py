from abc import ABC, abstractmethod


class Transaksi(ABC):
    @abstractmethod
    def proses(self, jumlah: int) -> None:
        ...


class Tabungan(Transaksi):
    def __init__(self, saldo: int = 0) -> None:
        self.__saldo = saldo  # private: saldo harus private

    @property
    def saldo(self) -> int:
        return self.__saldo

    def proses(self, jumlah: int) -> None:
        if jumlah > self.__saldo:
            print(f"Penarikan gagal: saldo Tabungan tidak cukup (saldo: {self.__saldo:,})")
            return
        self.__saldo -= jumlah


class Giro(Transaksi):
    def __init__(self, saldo: int = 0) -> None:
        self.__saldo = saldo

    @property
    def saldo(self) -> int:
        return self.__saldo

    def proses(self, jumlah: int) -> None:
        if jumlah > self.__saldo:
            print(f"Penarikan gagal: saldo Giro tidak cukup (saldo: {self.__saldo:,})")
            return
        self.__saldo -= jumlah


def cetak_saldo(akun) -> None:
    print(f"saldo {akun.saldo:,}".replace(",", "."))


if __name__ == "__main__":
    t = Tabungan(100_000)
    t.proses(40_000)
    cetak_saldo(t)  # expected: saldo 60.000
