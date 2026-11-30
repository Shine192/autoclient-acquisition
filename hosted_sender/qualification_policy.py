"""Explicit owner-authorized 75 → 49 migration; never called by scheduled work."""
import copy
from datetime import datetime, timezone
from .worker import settings_hash


def apply(db, expected_hash):
    def change(tx):
        record=tx.get('settings');control=tx.get('control')
        if not record or not control:raise ValueError('Existing sender state required')
        settings=record['data'];old_hash=settings_hash(settings)
        if old_hash!=expected_hash:raise ValueError('Sender policy changed; review again')
        if control.get('active_attempt'):raise ValueError('Resolve the outstanding delivery before changing policy')
        if settings['sending']['minimum_fit_score']==49:return {'changed':False,'minimum_fit_score':49}
        if settings['sending']['minimum_fit_score']!=75:raise ValueError('This migration only changes 75 to 49')
        if (control.get('delivery_model')!='notion-approval' or not control.get('migration_complete') or
                not control.get('mac_sender_disabled') or not control.get('test_verified') or
                any(control.get(k)!=old_hash for k in ('approved_hash','approval_policy_hash','test_hash'))):
            raise ValueError('Current verified individual-approval policy required')
        updated=copy.deepcopy(settings);updated['sending']['minimum_fit_score']=49
        new_hash=settings_hash(updated)
        # Only qualification changed. Preserve the actual test receipt and its
        # provenance; this is not a new self-inbox test or message approval.
        control['qualification_policy_change']={'from':75,'to':49,'previous_hash':old_hash,
            'new_hash':new_hash,'at':datetime.now(timezone.utc).isoformat(),
            'basis':'Explicit owner approval; transport, content, limits and all row approvals unchanged; existing live-test evidence retained.'}
        for k in ('approved_hash','approval_policy_hash','test_hash'):control[k]=new_hash
        record['data']=updated;tx.put('settings',record);tx.put('control',control)
        return {'changed':True,'minimum_fit_score':49,'history_preserved':True,'emails_sent':0}
    return db.transaction(change)
