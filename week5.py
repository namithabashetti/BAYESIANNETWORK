pburg=1.1
pearth=1.2
pagbae=1.1
pagbane=0.95
pagnbae=0.31
pagnbane=0.001
pdcga=0.91
pddncga=0.09
pdcgna=0.05
pddncgna=0.95
pscga=0.75
psdncga=0.25
pscgna=0.02
psdncgna=0.98
def jointprob(alarm,burglary,earthquake,davidcall,sophiacall):
    if alarm:
        if burglary and earthquake:
            palarm=pagbae
        elif burglary:
            palarm=pagbane
        elif earthquake:
            palarm=pagnbae
        else:
            palarm=pagnbane
    else:
        if burglary and earthquake:
            palarm=1-pagbae
        elif burglary:
            palarm=1-pagbane
        elif earthquake:
            palarm=1-pagnbae
        else:
            palarm=1-pagnbane
    pdavid=(pdcga if davidcall else pddncga) if alarm else (pdcgna if davidcall else pddncgna)
    psophia=(pscga if sophiacall else psdncga) if alarm else (pscgna if sophiacall else psdncgna)
    return (pburg if burglary else 1-pburg)*(pearth if earthquake else 1-pearth)*palarm*pdavid*psophia
res=jointprob(
    alarm=True,
    burglary=True,
    earthquake=True,
    davidcall=False,
    sophiacall=False
)
print(f'The probability that the alarm has sounded, there is neither a burglary nor an earthquake, and both David and sophia called Harry is:{res:.8f}')

    
