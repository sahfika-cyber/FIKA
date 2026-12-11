saldo = 8000000

def tarik_tunai(pin, nominal):
    result ="gagal" 
    global saldo
    if pin==412261:
        saldo = saldo-nominal
        print("anda berhasil tarik uang {}".format(nominal))
        print("sisa saldo {}".format(saldo))
        result = "sukses"
    else:
        print("pin anda salah")

    return result
def transfer_uang(pin,norek,nominal):

proses_tarik = tarik_tunai(1234561, 3000000)
print(proses_tarik)

def transfer_uang(pin,norek,nominal):

