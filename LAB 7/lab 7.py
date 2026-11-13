#LAB 7 UNIFICATION IN FIRST ORDER LOGIC
def is_variable(expr):
    # A variable is represented as a string starting with a lowercase letter
    return isinstance(expr, str) and len(expr) > 0 and expr[0].islower()

def is_constant(expr):
    # A constant is represented as a string starting with an uppercase letter, or a primitive scalar like an integer
    if isinstance(expr, (int, float)):
        return True
    if isinstance(expr, str) and len(expr) > 0 and expr[0].isupper():
        return True
    return False

def occurs_in(var, expr):
    # Occur check helper function
    if var == expr:
        return True
    if isinstance(expr, list):
        return any(occurs_in(var, arg) for arg in expr)
    return False

def apply_substitution(subst, expr):
    # Apply substitution dictionary {var: value} to an expression
    if not subst:
        return expr
    if is_variable(expr):
        return subst.get(expr, expr)
    if isinstance(expr, list):
        return [apply_substitution(subst, arg) for arg in expr]
    return expr

def unify(psi1, psi2):
    # Step 1: If Psi1 or Psi2 is a variable or constant
    if is_variable(psi1) or is_constant(psi1) or is_variable(psi2) or is_constant(psi2):
        # a) If Psi1 and Psi2 are identical, return NIL (empty substitution dict)
        if psi1 == psi2:
            return {}

        # b) Else if Psi1 is a variable
        elif is_variable(psi1):
            # a. then if Psi1 occurs in Psi2, return FAILURE
            if occurs_in(psi1, psi2):
                return "FAILURE"
            # b. Else return {Psi2 / Psi1}
            else:
                return {psi1: psi2}

        # c) Else if Psi2 is a variable
        elif is_variable(psi2):
            # a. If Psi2 occurs in Psi1, return FAILURE
            if occurs_in(psi2, psi1):
                return "FAILURE"
            # b. Else return {Psi1 / Psi2}
            else:
                return {psi2: psi1}

        # d) Else return FAILURE
        else:
            return "FAILURE"

    # Step 2: If the initial Predicate symbol in Psi1 and Psi2 are not same, then return FAILURE.
    if psi1[0] != psi2[0]:
        return "FAILURE"

    # Step 3: If Psi1 and Psi2 have a different number of arguments, then return FAILURE.
    if len(psi1) != len(psi2):
        return "FAILURE"

    # Step 4: Set Substitution set (SUBST) to NIL
    subst = {}

    # Step 5: For i=1 to number of elements in Psi1 (excluding the predicate name at index 0)
    for i in range(1, len(psi1)):
        # a) Call Unify function with the ith element of Psi1 and ith element of Psi2, and put the result into S.
        arg1 = apply_substitution(subst, psi1[i])
        arg2 = apply_substitution(subst, psi2[i])
        s = unify(arg1, arg2)

        # b) If S = failure then return Failure
        if s == "FAILURE":
            return "FAILURE"

        # c) If S != NIL then do:
        if s != {}:
            # a. Apply S to the remainder of both L1 and L2 (handled dynamically in the loop above using apply_substitution)
            # b. SUBST = APPEND(S, SUBST)
            # Update the existing substitution set
            temp_subst = subst.copy()
            for var, val in s.items():
                # Apply new substitution to existing substitution values
                for key in temp_subst:
                    temp_subst[key] = apply_substitution({var: val}, temp_subst[key])
                temp_subst[var] = val
            subst = temp_subst

    # Step 6: Return SUBST
    return subst

# ---------------- TESTS ----------------

def run_test(psi1, psi2):
    print(f"Unify:\n  Psi1: {psi1}\n  Psi2: {psi2}")
    result = unify(psi1, psi2)
    print(f"Result: {result}\n")

# Test 1: Simple constant matching
run_test(['P', 'A'], ['P', 'A'])

# Test 2: Variable binding
run_test(['P', 'x', 'B'], ['P', 'A', 'y'])

# Test 3: Occur Check Failure
run_test(['P', 'x'], ['P', ['f', 'x']])

# Test 4: Mismatched Predicates
run_test(['P', 'x'], ['Q', 'x'])

# Test 5: Compound expressions unification
run_test(['P', 'x', ['f', 'x']], ['P', 'y', ['f', 'A']])