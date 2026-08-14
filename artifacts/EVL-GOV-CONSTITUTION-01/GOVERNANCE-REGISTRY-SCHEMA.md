# Governance Registry Schema

Each entry requires `authority_id`, `role`, nullable human `actor_id`, exact `namespaces`, exact `repository_scope`, `public_key_id`, `authentication_method`, `status`, `effective_from`, `constitution_record`, nullable `delegation_record`, nullable `rotation_record`, and nullable `revocation_record`. Only verified effective records may be `ACTIVE`.

