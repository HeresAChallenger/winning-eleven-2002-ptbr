# nomes dos jogadores: tabela, nomes longos guardados à parte e desvio nas rotinas que escrevem na tela
import json,struct,unicodedata
RAIZ='/root/work/'
BLOCO=0x801F3000   # memória livre acima do jogo: texto dos nomes longos
AJUDA=0x801F2FF0+0x3010  # 0x801F6000: rotinas
MAI=dict(zip('ÉÓÁÖÜ',(0xec,0xee,0xf2,0xf9,0xfb)))
NOVAS='åæèëïñöøüäð'   # ð guarda o desenho do ß
FICA=set('áâãàéêíóôõúç'+NOVAS+'ÉÓÁÖÜ')
def limpa(t):
    t=t.replace('ß','ð');return ''.join(c if ord(c)<128 or c in FICA else unicodedata.normalize('NFD',c)[0] for c in t)
def cod(t):return bytes(MAI.get(c,ord(c)) for c in limpa(t))
def lista():
    N,E=json.load(open(RAIZ+'nomes/nomes_final.json'));return [x['r'] for x in N],[x['r'] for x in E]
def tudo(P,asm,at):
    N,E=lista();assert len(N)==1449 and len(E)==462
    bl=bytearray();pos={}
    def ent(t):
        s=cod(t)
        if len(s)<=10:return s.ljust(10,b'\0')
        if s not in pos:
            i=bytes(bl).find(s+b'\0')
            if i<0:i=len(bl);bl.extend(s+b'\0')
            pos[s]=i
        i=pos[s];assert i<4096;return bytes((1,0x40+(i>>6),0x40+(i&63))).ljust(10,b'\0')
    # nomes longos das versões já distribuídas ficam no mesmo lugar: os saves guardam essa posição
    for t in json.load(open(RAIZ+'nomes/ordem_longos.json')):ent(t)
    T=[bytearray(ent(t)) for t in N];X=[ent(t) for t in E]
    k=0;q=bytes(bl)
    for e in T:
        if 0 in e:
            for j in range(e.index(0)+1,10):
                if k<len(q):e[j]=q[k];k+=1
    assert k==len(q),(k,len(q));print('nomes longos',len(pos),'bytes',len(q))
    exe=P('SLPM_870.56');A=at('SLPM_870.56');o=A(0x80055ff8);exe[o:o+14490]=b''.join(T)
    s=P('SELECT.BIN');s[0x1808:0x1808+4620]=b''.join(X)
    # nomes de fábrica que o Edit Mode devolve em "Padrão": lista de ponteiros da SELECTC
    c=P('SELECTC.BIN');C=at('SELECTC.BIN');q=C(0x8010ed88);ini,fim=C(0x800fecd8),C(0x80101a20);u=bytearray();lug={}
    S=[ent(t).rstrip(b'\0')+b'\0' for t in N]
    for z in sorted(set(S),key=lambda z:(-len(z),z)):
        i=bytes(u).find(z)
        if i<0:i=len(u);u+=z
        lug[z]=i
    print('nomes de fábrica',len(u),'de',fim-ini);assert len(u)<=fim-ini;c[ini:fim]=u.ljust(fim-ini,b'\0')
    for i,z in enumerate(S):struct.pack_into('<I',c,q+4*i,0x800fecd8+lug[z])
    # se a palavra começa com 1, aponta para o texto longo; se começa com 2, abre o nome de 12 letras (nome12.py)
    import nome12;comum,ABRE12=nome12.expansor(asm)
    def exp(r):return f'''
     lbu $at,0($%s)
     addiu $t9,$zero,1
     bne $at,$t9,d%s
     addiu $t9,$zero,2
     lbu $at,1($%s)
     lbu $t9,2($%s)
     sll $at,$at,6
     addu $at,$at,$t9
     lui $t9,0x801f
     addu $at,$at,$t9
     b f%s
     addiu $%s,$at,{0x3000-0x40*64-0x40}
     d%s:
     bne $at,$t9,f%s
     nop
     addiu $sp,$sp,-16
     sw $ra,0($sp)
     sw $a0,4($sp)
     jal {ABRE12}
     move $a0,$%s
     lw $ra,0($sp)
     lw $a0,4($sp)
     addiu $sp,$sp,16
     move $%s,$at
     f%s:'''.replace('%s',r)
    L={'h1':'lw $s1,8($s5)\n nop'+exp('s1'),'h2':'lw $s3,8($s4)\n nop'+exp('s3'),'h3':'lw $s0,8($s3)\n nop'+exp('s0'),
       'h4':exp('a1').lstrip(),'h5':exp('s0').lstrip()+'\n lbu $a1,0($s0)'}
    end={};cod_=comum;p=AJUDA+len(comum)
    for n,c in L.items():
        end[n]=p;b=asm(c+'\n jr $ra\n nop\n',p);cod_+=b;p+=len(b)
    ini=0x80061b30;TAB=0x80055ff8
    W,Z=listas(asm,P('SELECT3.BIN'),at('SELECT3.BIN'),end['h4']);n=0
    for f in('SELECT3.BIN','SELECT4.BIN'):
        d=P(f)
        for i in range(0,len(d)-3,4):
            if d[i:i+4]==W:d[i:i+4]=Z;n+=1
    assert n==9,n
    boot=lambda src:asm(f'''
     lui $t0,{TAB>>16}
     ori $t0,$t0,{TAB&0xffff}
     lui $t1,{BLOCO>>16}
     ori $t1,$t1,{BLOCO&0xffff}
     addiu $t2,$zero,1449
     ent:
     addiu $t3,$zero,10
     le:
     lbu $t4,0($t0)
     addiu $t0,$t0,1
     beqz $t4,folga
     addiu $t3,$t3,-1
     bnez $t3,le
     nop
     b prox
     nop
     folga:
     beqz $t3,prox
     nop
     lbu $t4,0($t0)
     sb $zero,0($t0)
     sb $t4,0($t1)
     addiu $t0,$t0,1
     addiu $t1,$t1,1
     b folga
     addiu $t3,$t3,-1
     prox:
     addiu $t2,$t2,-1
     bnez $t2,ent
     nop
     lui $t0,{src>>16}
     ori $t0,$t0,{src&0xffff}
     lui $t1,{AJUDA>>16}
     ori $t1,$t1,{AJUDA&0xffff}
     addiu $t2,$zero,{len(cod_)//4}
     cp:
     lw $t4,0($t0)
     addiu $t0,$t0,4
     sw $t4,0($t1)
     addiu $t2,$t2,-1
     bnez $t2,cp
     addiu $t1,$t1,4
     j 0x80010008
     nop
    ''',ini)
    n=len(boot(ini));b=boot(ini+n);assert len(b)==n
    print('ajuda',len(cod_),'cauda do executável',n+len(cod_),'de',len(exe)-A(ini));z=A(ini);assert not any(exe[z:z+n+len(cod_)]),'cauda ocupada';exe[z:z+n+len(cod_)]=b+cod_
    assert z+n+len(cod_)<=len(exe);struct.pack_into('<I',exe,0x10,ini)
    def liga(prog,pc,velho,h):
        d=P(prog);i=at(prog)(pc);w=struct.unpack_from('<I',d,i)[0];assert w==struct.unpack('<I',asm(velho,pc))[0],(prog,hex(pc),hex(w))
        struct.pack_into('<I',d,i,0x0c000000|(end[h]>>2&0x3ffffff))
    liga('SLPM_870.56',0x80031ca4,'lw $s1,8($s5)','h1');liga('SELECT3.BIN',0x800d6c50,'lw $s1,8($s5)','h1')
    liga('SELECTC.BIN',0x8010aa9c,'lw $s3,8($s4)','h2');liga('SLPM_870.56',0x800324fc,'lw $s0,8($s3)','h3')
    liga('REPLAYS.BIN',0x8015485c,'lbu $a1,0($s0)','h5')

def listas(asm,s3,at,abre):
    """listas da Liga Mestre: desenha o nome inteiro na casa que o jogo reserva para ideogramas (96x16) e usa um retângulo só"""
    ini,fim=0x800d0110,0x800d05dc
    c=asm(f"""
     addiu $sp,$sp,-0x68
     sw $ra,0x64($sp)
     sw $s0,0x40($sp)
     sw $s1,0x44($sp)
     sw $s2,0x48($sp)
     sw $s3,0x4c($sp)
     sw $s4,0x50($sp)
     sw $s5,0x54($sp)
     sw $s6,0x58($sp)
     sw $s7,0x5c($sp)
     sw $a0,0x38($sp)
     sw $a2,0x3c($sp)
     sw $a3,0x34($sp)
     jal {abre}
     move $s0,$a1
     addiu $t0,$a1,10
     beq $s0,$a1,curto
     move $s0,$a1
     addiu $t0,$a1,64
     curto:
     sw $t0,0x2c($sp)
     lui $a0,0x8014
     ori $a0,$a0,0x1000
     jal 0x80038bec
     addiu $a1,$zero,0xc00
     move $s1,$s0
     move $s2,$zero
     move $s3,$zero
     medir:
     lw $t1,0x2c($sp)
     lbu $t0,0($s1)
     beq $s1,$t1,medido
     nop
     beqz $t0,medido
     nop
     jal {ini}+LETRA
     move $a1,$s1
     addu $s1,$s1,$v1
     addu $s2,$s2,$v0
     b medir
     addiu $s3,$s3,1
     medido:
     beqz $s3,saida
     move $v0,$zero
     addiu $s4,$s2,-96
     bgtz $s4,aperta
     nop
     move $s4,$zero
     aperta:
     subu $s5,$s2,$s4
     move $s6,$zero
     move $s2,$zero
     desenha:
     lw $t1,0x2c($sp)
     lbu $t0,0($s0)
     beq $s0,$t1,pronto
     nop
     beqz $t0,pronto
     nop
     jal {ini}+LETRA
     move $a1,$s0
     addu $s0,$s0,$v1
     beqz $v0,desenha
     move $s7,$v0
     lbu $t0,0x11($sp)
     lbu $t1,0x12($sp)
     srl $t2,$t0,2
     addiu $t2,$t2,640
     sh $t2,0x18($sp)
     addiu $t1,$t1,256
     sh $t1,0x1a($sp)
     addiu $t1,$zero,4
     sh $t1,0x1c($sp)
     addiu $t1,$zero,16
     sh $t1,0x1e($sp)
     addiu $a0,$sp,0x18
     jal 0x800392c4
     lui $a1,0x8014
     jal 0x80038fb8
     move $a0,$zero
     lbu $t0,0x11($sp)
     lui $t8,0x8014
     lui $v1,0x8014
     andi $t0,$t0,3
     move $t1,$zero
     linha:
     move $t2,$zero
     coluna:
     addu $t3,$t0,$t2
     srl $t4,$t3,1
     addu $t4,$t4,$t8
     lbu $t5,0($t4)
     andi $t3,$t3,1
     beqz $t3,par
     addu $t6,$s2,$t2
     srl $t5,$t5,4
     par:
     andi $t5,$t5,15
     beqz $t5,pula
     slti $t7,$t6,96
     beqz $t7,pula
     sll $t7,$t1,7
     addu $t6,$t6,$t7
     addu $t6,$t6,$v1
     lbu $t7,0x1400($t6)
     nop
     sltu $t7,$t7,$t5
     beqz $t7,pula
     nop
     sb $t5,0x1400($t6)
     pula:
     addiu $t2,$t2,1
     bne $t2,$s7,coluna
     nop
     addiu $t1,$t1,1
     addiu $t3,$zero,16
     bne $t1,$t3,linha
     addiu $t8,$t8,8
     addu $s2,$s2,$s7
     addu $s6,$s6,$s4
     divide:
     sltu $t0,$s6,$s3
     bnez $t0,desenha
     nop
     subu $s6,$s6,$s3
     b divide
     addiu $s2,$s2,-1
     pronto:
     lui $a1,0x8014
     ori $a1,$a1,0x1000
     addiu $t0,$a1,0x400
     move $t1,$a1
     addiu $t2,$zero,16
     junta:
     addiu $t3,$zero,48
     dois:
     lbu $t4,0($t0)
     lbu $t5,1($t0)
     addiu $t0,$t0,2
     sll $t5,$t5,4
     or $t4,$t4,$t5
     sb $t4,0($t1)
     addiu $t3,$t3,-1
     bnez $t3,dois
     addiu $t1,$t1,1
     addiu $t2,$t2,-1
     bnez $t2,junta
     addiu $t0,$t0,32
     lbu $t0,0x3c($sp)
     addiu $t4,$zero,24
     srl $t1,$t0,4
     andi $t0,$t0,15
     sll $t0,$t0,4
     sll $t2,$t1,3
     sll $t3,$t1,4
     addu $s6,$t2,$t3
     addiu $t1,$s6,0x180
     sh $t1,0x18($sp)
     addiu $t1,$t0,0x100
     sh $t1,0x1a($sp)
     sh $t4,0x1c($sp)
     addiu $t4,$zero,16
     sh $t4,0x1e($sp)
     move $s7,$t0
     jal 0x80039264
     addiu $a0,$sp,0x18
     jal 0x80038fb8
     move $a0,$zero
     lw $a0,0x38($sp)
     lw $a3,0x34($sp)
     lbu $t0,0x80($sp)
     lhu $t1,0x7c($sp)
     addiu $t2,$zero,2
     beq $t0,$t2,direita
     subu $t1,$t1,$s5
     addiu $t2,$zero,3
     bne $t0,$t2,esquerda
     nop
     sra $t1,$t1,1
     direita:
     addu $a3,$a3,$t1
     esquerda:
     sw $zero,0($a0)
     sh $a3,4($a0)
     lhu $t0,0x78($sp)
     sll $t1,$s6,2
     sh $t0,6($a0)
     sh $s5,8($a0)
     addiu $t2,$zero,16
     sh $t2,10($a0)
     addiu $t0,$zero,0x16
     sh $t0,12($a0)
     sb $t1,14($a0)
     sb $s7,15($a0)
     sh $t2,16($a0)
     addiu $t0,$zero,0x1f4
     sh $t0,18($a0)
     addiu $t0,$zero,0x80
     sb $t0,20($a0)
     sb $t0,21($a0)
     sb $t0,22($a0)
     addiu $v0,$zero,1
     saida:
     lw $ra,0x64($sp)
     lw $s0,0x40($sp)
     lw $s1,0x44($sp)
     lw $s2,0x48($sp)
     lw $s3,0x4c($sp)
     lw $s4,0x50($sp)
     lw $s5,0x54($sp)
     lw $s6,0x58($sp)
     lw $s7,0x5c($sp)
     jr $ra
     addiu $sp,$sp,0x68
     letra:
     sw $ra,0x60($sp)
     sw $a1,0x30($sp)
     sb $zero,0x13($sp)
     jal 0x8008ef60
     addiu $a0,$sp,0x10
     lw $a1,0x30($sp)
     lw $ra,0x60($sp)
     lbu $t0,0($a1)
     lbu $v0,0x13($sp)
     addiu $t0,$t0,-0x80
     sltiu $v1,$t0,0x20
     jr $ra
     addiu $v1,$v1,1
    """.replace(f'jal {ini}+LETRA','jal letra'),ini)
    print('listas',len(c),'de',fim-ini);assert len(c)<=fim-ini
    a=at(ini);s3[a:a+fim-ini]=c.ljust(fim-ini,b'\0')
    import struct as S
    W=S.pack('<I',0x0c000000|(0x800d0200>>2&0x3ffffff));Z=S.pack('<I',0x0c000000|(ini>>2&0x3ffffff));return W,Z
