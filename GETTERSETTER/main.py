from sistem_kasir import Produk, Keranjang

p1 = Produk("Kopi Kenangan", 25000, 10)
print(p1.harga)
p1.harga = 27500
p2 = Produk("Susu UHT", 18000, 5)
p3 = Produk("mie ayam geprek", 25000, 2)

keranjang_saya = Keranjang(member=True)

keranjang_saya.tambah_produk(p1, 2)
keranjang_saya.tambah_produk(p2, 8)
keranjang_saya.tambah_produk(p3, 1)

#keranjang_saya.cetak_struk()
keranjang_saya.bayar(200000)