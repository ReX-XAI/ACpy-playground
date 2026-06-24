from ac_utils import *

# exogenous variables
exST = Bool('exST')
exBT = Bool('exBT')

# endogenous variables
ST = Bool('ST')
BT = Bool('BT')
SH = Bool('SH')
BH = Bool('BH')
BS = Bool('BS')

F = {
ST: exST,
BT: exBT,
SH: ST,
BH: And(BT, Not(SH)),
BS: Or(BH, SH)
}

context = And(exST, exBT)

outcome = BS
potential_causes = [ST, BT]

print(compute_actual_causes(F, context, potential_causes, outcome))






