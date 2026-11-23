import struct

S = [7,12,17,22]*4 + [5,9,14,20]*4 + [4,11,16,23]*4 + [6,10,15,21]*4
K = [int(abs(__import__('math').sin(i + 1)) * (1 << 32)) & 0xffffffff
     for i in range(64)]

def md5(data: bytes, iv=(0x67452301, 0xefcdab89, 0x98badcfe, 0x10325476), processed_len: int = 0) -> bytes:
    a0, b0, c0, d0 = iv
    total_len = processed_len + len(data)
    msg = data + b'\x80' + b'\x00' * ((55 - total_len) % 64)
    msg += struct.pack('<Q', total_len * 8)

    for off in range(0, len(msg), 64):
        M = struct.unpack('<16I', msg[off:off + 64])
        a, b, c, d = a0, b0, c0, d0
        for i in range(64):
            if i < 16:
                f, g = (b & c) | (~b & d), i
            elif i < 32:
                f, g = (d & b) | (~d & c), (5 * i + 1) % 16
            elif i < 48:
                f, g = b ^ c ^ d, (3 * i + 5) % 16
            else:
                f, g = c ^ (b | ~d), (7 * i) % 16
            f = (f + a + K[i] + M[g]) & 0xffffffff
            a, d, c, b = d, c, b, (b + ((f << S[i]) | (f >> (32 - S[i])))) & 0xffffffff
        a0 = (a0 + a) & 0xffffffff
        b0 = (b0 + b) & 0xffffffff
        c0 = (c0 + c) & 0xffffffff
        d0 = (d0 + d) & 0xffffffff

    return struct.pack('<4I', a0, b0, c0, d0)

data_1 = b'atack'
data_2 = b'secret_key_ivanov_danilamsg_from_alice\x80\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x30\x01\x00\x00\x00\x00\x00\x00atack'
print(md5(data=data_1, iv=(0x81dfedd9, 0x43232ecb, 0xe7fb5832, 0x82e45cf0), processed_len=64).hex())
print(md5(data=data_2).hex())
