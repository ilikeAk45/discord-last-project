import random


def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>"
    password = ""

    for i in range(pass_length):
        password += random.choice(elements)
        return password

def tips():
    tips_p = ["kurangi penggunaan kendaraan bermotor", 
            "tidak membuang sampah semabarangan",
            "menggunakan kendaraan umum (bus, angkot)",
            "jangan membuang sampah sembarangan"
           ]
    hasil = random.choice(tips_p)
    return hasil


        

