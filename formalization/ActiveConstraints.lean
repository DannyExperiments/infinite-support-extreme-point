import Std

namespace ActiveConstraints

/-- The accumulated weight of the distinguished prefix, scaled by the current block. -/
def prefixUnits : Nat → Nat
  | 0 => 0
  | n + 1 => 2 * (prefixUnits n + 1)

theorem active_budget (n : Nat) : prefixUnits n + 2 = 2 ^ (n + 1) := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [prefixUnits, Nat.pow_succ, ← ih]
    omega

/-- Sum of the perturbations at the distinguished earlier coordinates. -/
def perturbationPrefix (h : Nat → Nat → Rat) : Nat → Rat
  | 0 => 0
  | n + 1 => perturbationPrefix h n + h n 0

/-- The perturbation equations coming from one active constraint per pair. -/
def PairEquations (h : Nat → Nat → Rat) : Prop :=
  ∀ n, perturbationPrefix h n + h n 0 + h n 1 = 0 ∧
       perturbationPrefix h n + h n 0 + h n 2 = 0 ∧
       perturbationPrefix h n + h n 1 + h n 2 = 0

theorem pair_kernel (a b c : Rat)
    (ab : a + b = 0) (ac : a + c = 0) (bc : b + c = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 := by
  grind

theorem blocks_rigid (h : Nat → Nat → Rat) (equations : PairEquations h) (n : Nat) :
    h n 0 = 0 ∧ h n 1 = 0 ∧ h n 2 = 0 := by
  have vanishAt (m : Nat) (hp : perturbationPrefix h m = 0) :
      h m 0 = 0 ∧ h m 1 = 0 ∧ h m 2 = 0 := by
    have eq := equations m
    rw [hp] at eq
    exact pair_kernel (h m 0) (h m 1) (h m 2) (by grind) (by grind) (by grind)
  apply vanishAt
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [perturbationPrefix, ih, (vanishAt n ih).1]
    grind

end ActiveConstraints

#print axioms ActiveConstraints.active_budget
#print axioms ActiveConstraints.pair_kernel
#print axioms ActiveConstraints.blocks_rigid
