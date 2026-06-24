from ac_utils import *

# exogenous variables
exL = Bool('exL')
exMD = Bool('exMD')

# endogenous variables
L = Bool('L')
MD = Bool('MD')
FF = Bool('FF')

F = {
L: exL,
MD: exMD,
FF: And(L, MD)
}

context = And(exL, exMD)
outcome = FF
potential_causes = [L, MD]

print(compute_actual_causes(F, context, potential_causes, outcome))