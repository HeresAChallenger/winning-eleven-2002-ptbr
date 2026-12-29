# nomes de até 12 letras digitados no Edit Mode: marca 2 + 9 bytes com 7 bits úteis (12 letras de 5 bits)
AJUDA=0x801F6000;ANEL=0x801F7F00
SINAIS=" .-'"   # valores 27 a 30
def codifica(t):
    v=0
    for c in t.ljust(12,"\0"):v=v<<5|(0 if c=="\0" else SINAIS.index(c)+27 if c in SINAIS else ord(c.lower())-96)
    v<<=3;return bytes([2]+[0x80|v>>7*(8-k)&127 for k in range(9)])
def expansor(asm):
    """AJUDA: recebe e devolve $a0 e volta por $ra; segunda rotina: abre em $at o nome de 12 letras, volta por $ra. Só mexem em $at e $t9"""
    um=lambda x:f"""
     lbu $at,0($a0)
     addiu $t9,$zero,1
     bne $at,$t9,dois
     addiu $t9,$zero,2
     lbu $at,1($a0)
     lbu $t9,2($a0)
     sll $at,$at,6
     addu $at,$at,$t9
     lui $t9,0x801f
     addu $at,$at,$t9
     jr $ra
     addiu $a0,$at,{0x3000-0x40*64-0x40}
     dois:
     beq $at,$t9,longo
     nop
     jr $ra
     nop
     longo:
     move $t9,$ra
     jal {x}
     nop
     move $ra,$t9
     jr $ra
     move $a0,$at
    """
    n=len(asm(um(AJUDA),AJUDA));A=AJUDA+n
    r=["t%d"%k for k in range(7)]+["a0","t7"]
    b=" addiu $sp,$sp,-40\n"+"".join(f" sw ${x},{4*k}($sp)\n" for k,x in enumerate(r))+f"""
     lui $t0,{(ANEL+0x8000)>>16}
     addiu $t0,$t0,{(ANEL&0xffff)-0x10000 if ANEL&0x8000 else ANEL&0xffff}
     lbu $t1,0x80($t0)
     nop
     addiu $t1,$t1,16
     andi $t1,$t1,0x70
     sb $t1,0x80($t0)
     addu $at,$t0,$t1
     move $t0,$at
     move $t2,$zero
     move $t3,$zero
     addiu $t4,$zero,12
     addiu $t5,$zero,0x20
     letra:
     slti $t6,$t3,5
     beqz $t6,tem
     nop
     addiu $a0,$a0,1
     lbu $t6,0($a0)
     sll $t2,$t2,7
     andi $t6,$t6,0x7f
     or $t2,$t2,$t6
     addiu $t3,$t3,7
     tem:
     addiu $t3,$t3,-5
     srlv $t6,$t2,$t3
     andi $t6,$t6,31
     beqz $t6,fim
     slti $t7,$t6,27
     beqz $t7,sinal
     addiu $t7,$t6,-27
     addiu $t6,$t6,0x60
     subu $t6,$t6,$t5
     b poe
     move $t5,$zero
     sinal:
     sll $t7,$t7,3
     lui $t6,{int.from_bytes(SINAIS.encode(),"little")>>16}
     ori $t6,$t6,{int.from_bytes(SINAIS.encode(),"little")&0xffff}
     srlv $t6,$t6,$t7
     addiu $t5,$zero,0x20
     poe:
     sb $t6,0($t0)
     addiu $t4,$t4,-1
     bnez $t4,letra
     addiu $t0,$t0,1
     fim:
     sb $zero,0($t0)
    """+"".join(f" lw ${x},{4*k}($sp)\n" for k,x in enumerate(r))+" jr $ra\n addiu $sp,$sp,40\n"
    return asm(um(A),AJUDA)+asm(b,A),A
