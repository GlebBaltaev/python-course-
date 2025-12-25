import sys
code = ['KOI8-R', 'CP1251', 'MACCYRILLIC', 'CP866', 'ISO-8859-5', 'CP855']
def decoder(encoded_data):
    for m in code:
        for k in code:
            for c in code:
                try:
                    intermediate_text = encoded_data.decode(m)
                    intermediate_text_dec = intermediate_text.encode(k)
                    final_text = intermediate_text_dec.decode(c)
                    if 'Зимбабве' in final_text:
                        return final_text
                except: 
                    pass

encoded_data = sys.stdin.buffer.read() 
result = decoder(encoded_data)
print(result)