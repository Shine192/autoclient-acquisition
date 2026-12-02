"""Dashboard labels only. No send authorization or record deletion."""
from .core import assess
from .review import sourced_candidate
from .targeting import target_check


def record_state(lead, sending, preferences, exclusions, delivery_state=''):
    raw=str(delivery_state or lead.get('delivery_state') or '')
    status=lead.get('status','')
    hidden=raw.startswith('Approved but blocked:')
    if status in ('Closed','Rejected','Do Not Contact','Replied','Interview','Won'):
        label='Stopped' if status in ('Closed','Rejected','Do Not Contact','Replied') else status
    elif status=='Sent':label='Sent'
    elif status=='Sending':label='Sending'
    elif hidden:label='Needs correction'
    elif status=='Scheduled' or raw.startswith('Approved and queued'):label='Scheduled'
    else:
        candidate=sourced_candidate(lead)
        complete=bool(candidate.get('draft') and candidate.get('email') in candidate.get('email_candidates',[]) and candidate.get('contact_source_url') and candidate.get('target_session'))
        if complete:
            complete=not target_check(candidate) and assess(candidate,preferences,exclusions)['score']>=sending['minimum_fit_score']
        label=('Approved' if status=='Approve' else 'Ready for approval') if complete else 'Needs research'
    return {'ui_status':label,'hidden_from_daily':hidden}
