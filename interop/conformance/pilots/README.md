# Executable pilot examples

From the repository root, run:

```sh
python3 interop/conformance/pilots/verify.py
```

Requires Python 3.10 or newer and the standard library. These examples exercise
the pinned pilot cases through synthetic reference implementations. The checked-in
fixture supplies the temperature, price, expiry, and refund inputs. The tests
define the expected outcomes independently and include a deduplication negative
control. The paid-session reference uses synthetic credits and local threads.

The evidence covers the checked-in references and fixtures. Live XRPL settlement,
world.evr runtime bindings, and independent interoperability remain open.
