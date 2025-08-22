import unicodedata
import re

v_chr_time = input("Qual seu time? ")
def ajuste_compara_char(p_char_compara):
    p_char_compara = ''.join(
        c for c in unicodedata.normalize('NFD', p_char_compara)
        if unicodedata.category(c) != 'Mn'
    )

    p_char_compara = re.sub(r'[^a-zA-Z0-9 ]', '', p_char_compara)
    p_char_compara = p_char_compara.upper()
    return p_char_compara

v_chr_time = ajuste_compara_char(v_chr_time)

if v_chr_time == 'GREMIO':
    print("Escolheu errado, escolha outro time para evitar problemas no coração")
else:
    print("Bons jogos " + v_chr_time + "!")
