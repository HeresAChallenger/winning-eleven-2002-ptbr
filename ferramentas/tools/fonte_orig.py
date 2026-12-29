# executa as funções originais de letra e devolve (tipo,u,v,larg,ret) por código
import struct,sys
sys.path.insert(0,'/root/work/tools')
from unicorn import *; from unicorn.mips_const import *
from lista import BASE,le
def maquina():
    m=Uc(UC_ARCH_MIPS,UC_MODE_MIPS32|UC_MODE_LITTLE_ENDIAN);m.mem_map(0,0x400000)
    m.mem_map(0x1f800000,0x1000)
    for n in('SLPM_870.56','SELECT.BIN'):
        b,o=BASE[n];m.mem_write(b&0x1fffff,le(n)[o:])
    return m
def chama(m,f,s,por_ponteiro=False,exe=True):
    m.mem_write(0x300000,bytes(64));m.mem_write(0x300020,s+b'\0\0\0')
    m.reg_write(UC_MIPS_REG_4,0x80300000);m.reg_write(UC_MIPS_REG_5,0x80300020 if por_ponteiro else s[0])
    m.reg_write(UC_MIPS_REG_29,0x80310000);m.reg_write(UC_MIPS_REG_31,0x80320000)
    m.emu_start(f,0x80320000,count=20000)
    return tuple(m.mem_read(0x300000,4))+(m.reg_read(UC_MIPS_REG_2),)
if __name__=='__main__':
    m=maquina()
    print([ (hex(c),chama(m,0x80032848,bytes([c]),True)) for c in(0x41,0x61,0x73,0xb1,0xde)])
    print(chama(m,0x80032848,'設'.encode('cp932'),True),chama(m,0x8008ef60,'あ'.encode('cp932'),True))
    print([(hex(c),chama(m,0x8008f480,bytes([c]))) for c in(0x41,0x61,0x73,0xb1,0xde)])
