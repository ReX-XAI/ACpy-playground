from z3 import *
from copy import copy
from itertools import chain, combinations

def is_true(model, context, formula):
    solver = Solver()
    solver.add(context)
    solver.add(model)
    solver.add(Not(formula))
    if solver.check() == unsat:
        return True
    else:
        return False

def check_value(model, context, var):
    solver = Solver()
    solver.add(context)
    solver.add(model)
    if solver.check() == sat:
        m = solver.model()
        return m[var]
    else:
        raise Exception("Model is not satisfiable with the context")

def causal_model(equations, interventions):
    equations = copy(equations)
    equations.update(interventions)
    return And([var == equations[var] for var in equations])

def powerset(iterable):
    s = list(iterable)
    return chain.from_iterable(combinations(s, r) for r in range(len(s)+1))

def compute_actual_causes(F, context, potential_causes, outcome):
    if not is_true(context, causal_model(F, {}), outcome):
        print("The outcome does not occur in the context")
        return None
    not_nec_minimal_causes = []
    for X in powerset(potential_causes):
        for W in powerset(F.keys()):
            if len(X) > 0 and set(X).isdisjoint(set(W)):
                interventions = {var: Not(F[var]) for var in X}
                for w in W:
                    interventions[w] = check_value(context, causal_model(F, {}), w)
                if not is_true(context, causal_model(F, interventions), outcome):
                    not_nec_minimal_causes.append(set(X))
                    break  # need to remove this when computing responsibility
    final_causes = []
    for cause in not_nec_minimal_causes:
        if not any(other.issubset(cause) for other in not_nec_minimal_causes if cause != other):
            final_causes.append(cause)
    return final_causes