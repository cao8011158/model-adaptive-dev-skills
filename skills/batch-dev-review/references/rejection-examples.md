# R002 · Unjustified rejection of valid inputs

These two historical cases illustrate how to distinguish real constraints on the current behavior from implementation gaps in other steps.

## An unrelated dead combatant blocks Shield

A valid Shield reaction should resolve during the correct window. When the target of a hit dropped to zero hit points, the old implementation also checked whether the other characters were still alive. Any other dead combatant on the field caused an otherwise valid reaction to fail.

A later turn handoff could not yet handle certain combinations of participants. Enforcing that limitation during Shield resolution blocked unrelated actions. The fix removed the extra check and preserved checks on permission to respond, timing, payment, and effects. Vary the number or allegiance of unrelated dead combatants and check that the reaction still resolves. Then confirm that unauthorized responses and responses outside the window never commit.

## A character with exhaustion cannot start the first turn

When a character has a valid level of exhaustion, the first turn should follow the applicable rules. The old implementation recognized only a few condition names. It saved initiative, but the allowlist blocked entry into the first turn. Retries failed too.

The implementation treated its early coverage limits as formal entry requirements. Expanding the list let individual examples through while still rejecting other valid conditions. A historical candidate accepted exhaustion and the poisoned condition, yet still filtered the entire set. Base the decision on the facts and rules required at this stage. Verify that a condition that takes effect only at the end of a turn cannot block the opening. Preserve rejections of invalid inputs such as a condition level inconsistent with the character's life state.
