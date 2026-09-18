"""Public canonical context entrypoint: no local fixture acceptance."""
import sys
import acceptance
if __name__ == "__main__":
 sys.argv.insert(1,"context")
 acceptance.main()
