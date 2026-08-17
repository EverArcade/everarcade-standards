# RC1 compatibility determination

Graph Runtime RC1 is qualified and its strict world intake identifiers remain recognizable, but the existing adopted adapter is not compatible unchanged. It hardcodes A1's runtime commit, tree, and qualification in package creation and verification, and therefore rejects RC1 before connection.

RC1 also adds load-bearing authenticated authority lifecycle and portable reconstitution behavior. The adopted adapter policy explicitly says that changing the exact compatible runtime set or intake semantics requires a new major adapter. `everarcade.world-graph-adapter.v1` must not be silently retargeted or accepted as-is.

Required successor: implement and focus-test a new governed adapter/profile identity that binds exact RC1, consumes authenticated READY/current-head semantics, exposes `everarcade.graph.current-head-reconstitution.v1`, and defines migration from the A1 tuple. Then submit a new authenticated Accepting Authority decision preserving A1.
