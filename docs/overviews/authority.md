# Authority

An authority is what one user gives to another user. It is later translated into capabilities. A capability is the seL4 token. Without a capability, nothing happens. Nothing on the critical path proceeds without a covering authority.

The bootstrap authority, storyboard name **any**, is a special authority. In essence it comes from the CONCRETE design team. It is given to the first user on the first node. King is that bootstrap role. Helen is the first holder’s human name.

Read [Authority](../concept-notes/authority.md), [Capability](../concept-notes/capability.md), and [Bootstrap authority](../concept-notes/bootstrap-authority.md).
