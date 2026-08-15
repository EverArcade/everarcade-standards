# world.evr provider storage policy v1

Identity: `world.evr.provider-storage-policy.v1`.

The provider derives storage identity from the authenticated installation's canonical runtime root. Every execution context is bound to that exact identity. Caller-selected paths and copied bytes convey no authority. Cross-root use is rejected unless governed storage migration completes first; migration does not make an existing context portable.
