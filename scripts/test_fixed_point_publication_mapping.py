#!/usr/bin/env python3
import copy
import json
import unittest

import publish_sequence37_candidate_store_currentness as publication


class PublicationMappingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.state = json.loads(publication.STATE_SOURCE.read_text())
        cls.root = json.loads(publication.ROOT_SOURCE.read_text())

    def validate(self, state=None, root=None, sequence=37, state_digest=publication.STATE_DIGEST, root_digest=publication.ROOT_DIGEST):
        publication.validate_publication_candidate(self.state if state is None else state, self.root if root is None else root, sequence, state_digest, root_digest)

    def hostile(self, *, state=None, root=None, sequence=37, state_digest=publication.STATE_DIGEST, root_digest=publication.ROOT_DIGEST):
        with self.assertRaises(ValueError):
            self.validate(state, root, sequence, state_digest, root_digest)

    def test_valid_pair(self): self.validate()
    def test_stale_state(self): self.hostile(state_digest=publication.OLD_STATE)
    def test_wrong_root(self): self.hostile(root_digest=publication.OLD_ROOT)
    def test_mismatched_state_root(self):
        root=copy.deepcopy(self.root); root["state_digest"]=publication.OLD_STATE; self.hostile(root=root)
    def test_wrong_sequence(self): self.hostile(sequence=36)
    def test_historical_substitution(self):
        old=json.loads((publication.STORE/"historical-roots"/(publication.OLD_ROOT[7:]+".json")).read_text()); self.hostile(root=old)
    def test_noncurrent_root(self):
        root=copy.deepcopy(self.root); root["lifecycle_state"]="HISTORICAL"; self.hostile(root=root)
    def test_partial_publication(self): self.hostile(state={})


if __name__ == "__main__":
    unittest.main()
