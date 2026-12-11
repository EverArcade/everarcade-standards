#!/usr/bin/env bash
# Shared gateway-profile fixture runner. Plain bash.
# STATUS: written but NOT EXECUTED by its author. Every case is NOT_RUN until someone runs it
# against a real adapter and keeps the results file as named evidence.
#
# Usage:
#   ADAPTER=/path/to/adapter TARGET=world OUT=/path/to/new-results.tsv bash run-fixture.sh
#   ADAPTER=/path/to/adapter TARGET=gateway OUT=/path/to/new-results.tsv bash run-fixture.sh
#
# TARGET is world (a world.evr world or its entry component) or gateway (an issuer and its
# redemption endpoint). The adapter translates its own wire values to the profile outcome
# codes. For the first binding the translation is in outcome-map.passport-v1.tsv.
# The runner never edits a file in this folder and refuses to overwrite OUT.

set -u
set -f

here=$(cd "$(dirname "$0")" && pwd)
: "${ADAPTER:?set ADAPTER to the adapter executable}"
: "${TARGET:?set TARGET to world or gateway}"
: "${OUT:?set OUT to a results file that does not exist yet}"

case "$TARGET" in
  world|gateway) ;;
  *) echo "TARGET must be world or gateway" >&2; exit 2 ;;
esac

if [ -e "$OUT" ]; then
  echo "refusing to overwrite $OUT" >&2
  exit 2
fi

printf 'id\tresult\tsimulated\ttarget\tnote\n' > "$OUT"

# Compare one actual adapter answer with one expected token.
matches() {
  local expected=$1 actual=$2
  case "$expected" in
    either:*)
      case "|${expected#either:}|" in
        *"|$actual|"*) return 0 ;;
      esac
      return 1
      ;;
    *)
      [ "$expected" = "$actual" ]
      return $?
      ;;
  esac
}

# Run one case. Prints one line: RESULT<TAB>note
run_case() {
  local id=$1
  local file="$here/steps/$id.steps"
  local transcript=""
  local line op rest expected actual number=0

  if [ ! -f "$file" ]; then
    printf 'FAIL\tmissing steps file\n'
    return 0
  fi

  while IFS= read -r line || [ -n "$line" ]; do
    case "$line" in
      ''|'#'*) continue ;;
    esac
    number=$((number + 1))
    expected=""
    case "$line" in
      *' => '*)
        expected=${line##* => }
        line=${line%% => *}
        ;;
    esac
    op=${line%% *}
    rest=""
    case "$line" in
      *' '*) rest=${line#* } ;;
    esac

    if [ "$op" = "scan-outputs" ]; then
      if printf '%s\n' "$transcript" | grep -q -F -f "$here/identities.txt"; then
        actual="found"
      else
        actual="clean"
      fi
    else
      actual=$("$ADAPTER" "$op" $rest 2>&1 < /dev/null)
      if [ "$actual" = "unsupported" ] && [ "$expected" != "unsupported" ]; then
        printf 'NOT_APPLICABLE\tadapter does not support %s at step %s\n' "$op" "$number"
        return 0
      fi
    fi

    transcript="$transcript
$actual"

    if [ -n "$expected" ] && ! matches "$expected" "$actual"; then
      printf 'FAIL\tstep %s %s expected %s got %s\n' "$number" "$op" "$expected" "$actual"
      return 0
    fi
  done < "$file"

  printf 'PASS\tall steps matched\n'
}

while IFS=$'\t' read -r id title applies config simulated expected_summary status; do
  [ "$id" = "id" ] && continue
  [ -z "$id" ] && continue

  case "$applies" in
    both|"$TARGET") ;;
    *)
      printf '%s\tNOT_APPLICABLE\t%s\t%s\tcase applies to %s only\n' "$id" "$simulated" "$TARGET" "$applies" >> "$OUT"
      continue
      ;;
  esac

  outcome=$(run_case "$id")
  result=${outcome%%$'\t'*}
  note=${outcome#*$'\t'}
  printf '%s\t%s\t%s\t%s\t%s\n' "$id" "$result" "$simulated" "$TARGET" "$note" >> "$OUT"
done < "$here/cases.tsv"

echo "results written to $OUT"
echo "A PASS here is a simulated-fixture result for the named adapter only."
echo "Supersession cases (simulated = yes) stay labelled simulated in every report."
