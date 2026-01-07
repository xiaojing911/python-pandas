encoded_text = """ðó áõø
ÕÓÅÒ         ÐÉÄ ¥ÃÐÕ ¥ÍÅÍ    ÖÓÚ   ÒÓÓ ÔÔÙ      ÓÔÁÔ ÓÔÁÒÔ   ÔÉÍÅ ÃÏÍÍÁÎÄ
..."""  # 此处替换为完整编码文本

decoded_lines = []
for line in encoded_text.splitlines():
    decoded_chars = []
    for ch in line:
        code_point = ord(ch)
        if code_point >= 128:
            decoded_chars.append(chr(code_point - 128))
        else:
            decoded_chars.append(ch)  # 理论上所有字符都应≥128，保留以防万一
    decoded_lines.append(''.join(decoded_chars))

decoded_text = '\n'.join(decoded_lines)
print(decoded_text)