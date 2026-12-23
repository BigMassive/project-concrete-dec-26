/-
  Concrete.Core — starter structures for Project CONCRETE (December 26 Prototype).

  September names are stable, except Capability: December uses Authority for the user grant.
  Conceptual type names are provisional.
-/

namespace Concrete

/-- Durable name. Encoding is a placeholder string. -/
structure Did where
  value : String
  deriving Repr, DecidableEq

/-- Commit CID currently named by a DID document. -/
structure ContentHead where
  name : Did
  commitCid : String
  deriving Repr, DecidableEq

/-- Person acting. Truth is the index-0 public key encoding. -/
structure Principal where
  publicKey : String
  deriving Repr, DecidableEq

/-- User grant for one verb on one resource. Later translated into seL4 capabilities. -/
structure Authority where
  holder : Principal
  verb : String
  resource : String
  deriving Repr, DecidableEq

/-- Provisional: a named region and a discrete interval. -/
structure TimeInterval where
  startTick : Nat
  endTick : Nat
  deriving Repr, DecidableEq

structure SpaceTimePiece where
  region : String
  interval : TimeInterval
  deriving Repr, DecidableEq

/-- Provisional four-valued conflict reading. -/
inductive ConflictValue where
  | true
  | false
  | neither
  | both
  deriving Repr, DecidableEq

end Concrete
