"""Synthetic semantic checks for package, identity, and profile fixtures."""
from dataclasses import dataclass
from hashlib import sha256


def package_outcome(content, digest, runtime, supported, rule_declared):
    if sha256(content).hexdigest() != digest:
        return "digest-mismatch"
    if runtime not in supported:
        return "unsupported-runtime"
    return "declared-only" if rule_declared else "accepted"


@dataclass(frozen=True)
class World:
    identifier: str
    revision: str
    controller: str


def upgrade(world, *, identifier, revision, predecessor, controller):
    if identifier != world.identifier:
        return "wrong-world"
    if controller != world.controller:
        return "unauthorized"
    if predecessor != world.revision:
        return "wrong-predecessor"
    return World(identifier, revision, controller)


def fork(world, identifier, controller):
    if identifier == world.identifier:
        return "fork-id-conflict"
    return World(identifier, world.revision, controller), (world.identifier, world.revision)


def resolve(requested_version, offered_versions, required, optional, supported,
            dependencies, installed, allow_omission):
    if not dependencies <= installed:
        return "missing-dependency"
    if requested_version not in offered_versions:
        return "unsupported-version"
    if not required <= supported:
        return "required-feature-unknown"
    if not allow_omission and not optional <= supported:
        return "optional-omission-forbidden"
    return requested_version
