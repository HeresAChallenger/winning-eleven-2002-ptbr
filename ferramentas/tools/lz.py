def dec(d,p):
    o=bytearray();c=0
    while 1:
        c>>=1
        if not c&0x100:c=d[p]|0xff00;p+=1
        a=d[p]
        if not c&1:o.append(a);p+=1;continue
        if not a&0x80:
            dist=(a&3)<<8|d[p+1];n=(a>>2)+3;p+=2
        elif not a&0x40:
            p+=1;dist=(a&15)+1;n=(a>>4)-6
        else:
            p+=1
            if a==0xff:return bytes(o),p
            n=a-0xb8;o+=d[p:p+n];p+=n;continue
        for _ in range(n):o.append(o[-dist])
