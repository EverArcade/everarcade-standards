#!/usr/bin/env bash
# Shared gateway-profile fixture runner. Plain bash.
# STATUS: written and parse-checked with bash -n only. NOT EXECUTED by its author.
# Every case is NOT_RUN until someone runs it against a real adapter and keeps the
# results file as named evidence.
#
# Usage:
#   ADAPTER=/path/to/adapter TARGET=world   OUT=/path/to/new-results.tsv bash run-fixture.sh
#   ADAPTER=/path/to/adapter TARGET=gateway OUT=/path/to/new-results.tsv bash run-fixture.sh
#
# Rules this runner enforces:
# - The adapter must answer "capabilities" with exit status 0, one operation per line.
# - A case that needs an operation the adapter did not declare is NOT_APPLICABLE only when
#   capabilities.tsv marks that operation optional for the target. Otherwise it is FAIL.
# - Every step must carry an expectation. Setup steps included.
# - A non-zero adapter exit status, or the answer "unsupported", makes the case FAIL.
# - "either:a|b" records which branch happened. "after:a=x,b=y" checks a later step
#   against the branch recorded last. A value inside after: may itself list
#   alternatives separated by "|".
# The runner never edits a file in this folder and refuses to overwrite OUT.

set -u
set -f

here=$(cd "$(dirname "$0")" && pwd)
: "${ADAPTER:?set ADAPTER to the adapter executable}"
: "${TARGET:?set TARGET to world or gateway}"
: "${OUT:?set OUT to a results file that does not exist yet}"

case "$TARGET" in
  world) column=2 ;;
  gateway) column=3 ;;
  *) echo "TARGET must be world or gateway" >&2; exit 2 ;;
esac

if [ -e "$OUT" ]; then
  echo "refusing to overwrite $OUT" >&2
  exit 2
fi

printf 'id\tresult\tsimulated\ttarget\tnote\n' > "$OUT"

declared=$("$ADAPTER" capabilities < /dev/null 2>&1)
declared_rc=$?

is_declared() {
  printf '%s\n' "$declared" | grep -q -x -F -- "$1"
}

# Prints required, optional, with-supersede or unknown for one operation.
fixture_need() {
  local need
  need=$(grep -E "^$1"$'\t' "$here/capabilities.tsv" | cut -f "$column")
  if [ -z "$need" ]; then
    echo unknown
  else
    echo "$need"
  fi
}

# Prints NOT_APPLICABLE or FAIL with a note, or nothing when every operation is available.
check_capabilities() {
  local id=$1 config=$2 file="$here/steps/$1.steps"
  local ops op first rest need
  ops=$(while read -r first rest; do
          case "$first" in ''|'#'*) continue ;; esac
          printf '%s\n' "$first"
        done < "$file" | sort -u)
  if [ "$config" = "recovery-on" ]; then
    ops="$ops
supersede"
  fi
  while read -r op; do
    [ -z "$op" ] && continue
    [ "$op" = "scan-outputs" ] && continue
    is_declared "$op" && continue
    need=$(fixture_need "$op")
    if [ "$need" = "with-supersede" ]; then
      if is_declared supersede; then need=required; else need=optional; fi
    fi
    if [ "$need" = "optional" ]; then
      printf 'NOT_APPLICABLE\toptional capability %s not declared\n' "$op"
    else
      printf 'FAIL\trequired capability %s not declared\n' "$op"
    fi
    return 0
  done <<< "$ops"
}

# Checks one answer against one expectation. Updates branch for "either:".
check_answer() {
  local expected=$1 actual=$2 spec key value want=""
  case "$expected" in
    either:*)
      case "|${expected#either:}|" in
        *"|$actual|"*) branch=$actual; return 0 ;;
      esac
      return 1
      ;;
    after:*)
      spec=${expected#after:}
      while IFS='=' read -r key value; do
        [ "$key" = "$branch" ] && want=$value
      done <<< "${spec//,/$'\n'}"
      [ -n "$want" ] || return 1
      case "|${want}|" in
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

# Runs one case. Prints one line: RESULT<TAB>note
run_case() {
  local id=$1
  local file="$here/steps/$id.steps"
  local transcript="" line op rest expected actual rc number=0
  branch=""

  while IFS= read -r line || [ -n "$line" ]; do
    case "$line" in
      ''|'#'*) continue ;;
    esac
    number=$((number + 1))
    case "$line" in
      *' => '*)
        expected=${line##* => }
        line=${line%% => *}
        ;;
      *)
        printf 'FAIL\tstep %s has no expectation\n' "$number"
        return 0
        ;;
    esac
    op=${line%% *}
    rest=""
    case "$line" in
      *' '*) rest=${line#* } ;;
    esac

    if [ "$op" = "scan-outputs" ]; then
      rc=0
      if printf '%s\n' "$transcript" | grep -q -F -f "$here/identities.txt"; then
        actual="found"
      else
        actual="clean"
      fi
    else
      actual=$("$ADAPTER" "$op" $rest 2>&1 < /dev/null)
      rc=$?
    fi

    transcript="$transcript
$actual"

    if [ "$rc" -ne 0 ]; then
      printf 'FAIL\tstep %s %s exited with status %s\n' "$number" "$op" "$rc"
      return 0
    fi
    if [ "$actual" = "unsupported" ]; then
      printf 'FAIL\tstep %s %s answered unsupported\n' "$number" "$op"
      return 0
    fi
    if ! check_answer "$expected" "$actual"; then
      printf 'FAIL\tstep %s %s expected %s got %s\n' "$number" "$op" "$expected" "$actual"
      return 0
    fi
  done < "$file"

  if [ "$number" -eq 0 ]; then
    printf 'FAIL\tno steps\n'
    return 0
  fi
  printf 'PASS\tall steps matched\n'
}

while IFS=$'\t' read -r id title applies config simulated expected_summary status; do
  [ "$id" = "id" ] && continue
  [ -z "$id" ] && continue

  if [ "$declared_rc" -ne 0 ]; then
    printf '%s\tFAIL\t%s\t%s\tcapabilities call exited with status %s\n' "$id" "$simulated" "$TARGET" "$declared_rc" >> "$OUT"
    continue
  fi

  case "$applies" in
    both|"$TARGET") ;;
    *)
      printf '%s\tNOT_APPLICABLE\t%s\t%s\tthe fixture defines this case for %s only\n' "$id" "$simulated" "$TARGET" "$applies" >> "$OUT"
      continue
      ;;
  esac

  if [ ! -f "$here/steps/$id.steps" ]; then
    printf '%s\tFAIL\t%s\t%s\tmissing steps file\n' "$id" "$simulated" "$TARGET" >> "$OUT"
    continue
  fi

  outcome=$(check_capabilities "$id" "$config")
  if [ -z "$outcome" ]; then
    outcome=$(run_case "$id")
  fi
  result=${outcome%%$'\t'*}
  note=${outcome#*$'\t'}
  printf '%s\t%s\t%s\t%s\t%s\n' "$id" "$result" "$simulated" "$TARGET" "$note" >> "$OUT"
done < "$here/cases.tsv"

echo "results written to $OUT"
echo "A PASS here is a simulated-fixture result for the named adapter only."
echo "Recovery cases (simulated = yes) stay labelled simulated in every report."
echo "The live pilot acceptance tests are separate and stay open."
