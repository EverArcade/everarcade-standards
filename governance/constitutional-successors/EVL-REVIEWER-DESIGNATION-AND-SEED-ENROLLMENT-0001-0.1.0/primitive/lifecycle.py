"""Pure state reducer for already cryptographically/authoritatively admitted events.
Admission, including independence revalidation, MUST precede this reducer.
No filesystem or canonical writes occur here.
"""
import copy
TRANSITIONS={'ELIGIBLE':{'DESIGNATED'},'DESIGNATED':{'SEED_ENROLLED','SUSPENDED','REVOKED','SUPERSEDED'},'SEED_ENROLLED':{'ACTIVE_REVIEWER','SUSPENDED','REVOKED','SUPERSEDED'},'ACTIVE_REVIEWER':{'SUSPENDED','REVOKED','SUPERSEDED'},'SUSPENDED':{'ACTIVE_REVIEWER','REVOKED','SUPERSEDED'},'REVOKED':set(),'SUPERSEDED':set()}
def apply(state,event):
 if event['id'] in state['events']:
  return ('IDEMPOTENT',copy.deepcopy(state)) if state['events'][event['id']]==event else ('REJECT_CONFLICT',copy.deepcopy(state))
 if event['predecessor']!=state['head']:return 'REJECT_PREDECESSOR',copy.deepcopy(state)
 if event['domain']!=state['domain'] or tuple(event['order'])<=tuple(state['order']):return 'REJECT_ORDER',copy.deepcopy(state)
 if event['target']!=state['enrollment']:return 'REJECT_TARGET',copy.deepcopy(state)
 if event['to'] not in TRANSITIONS[state['status']]:return 'REJECT_TRANSITION',copy.deepcopy(state)
 n=copy.deepcopy(state);n.update(status=event['to'],head=event['id'],order=event['order']);n['events'][event['id']]=copy.deepcopy(event)
 return 'APPLIED',n
