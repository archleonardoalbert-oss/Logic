from propositioin_class import Proposition
namespace = {'Proposition' : Proposition}




def Run(proposition : str) -> list[str]:
    list_prop = []
    for p in proposition:
        if p.isupper() and not p in list_prop:
            list_prop.append(p)
    print(list_prop)

    #Creacion de los predicados
    for p in list_prop:
        exec(f'{p} = Proposition(True)', namespace)

    #Evaluaciones
    b = 0
    while b < 2**len(list_prop):
        n = bin(b)
        interpretation = [int(d) for d in bin(b)[2:]]
        interpretation_r = [0] * (len(list_prop) - len(interpretation)) + interpretation
        for p in range(len(list_prop)):
            exec(f'{list_prop[p]}.value = {True if interpretation_r[p] == 1 else False}', namespace)
        
        result = eval(proposition, namespace)
        print(f'{interpretation_r} -> {result}')
        b += 1

    return




Run('A.ssi(B >> (C * D))')


