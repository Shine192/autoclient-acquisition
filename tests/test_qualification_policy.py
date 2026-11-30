import copy
import unittest
from hosted_sender.qualification_policy import apply
from hosted_sender.worker import settings_hash
from test_hosted_queue import Memory


class QualificationPolicyTests(unittest.TestCase):
    def setUp(self):
        self.db=Memory();s={'sending':{'minimum_fit_score':75,'daily_limit':50}}
        self.h=settings_hash(s)
        self.db.records={'settings':{'kind':'settings','data':s},'control':{
            'kind':'control','paused':False,'delivery_model':'notion-approval','migration_complete':True,
            'mac_sender_disabled':True,'test_verified':True,'approved_hash':self.h,
            'approval_policy_hash':self.h,'test_hash':self.h,'test_receipt':'old-test',
            'days':{'2026-11-30':3},'last_attempt':123,'reviewed_followups_enabled':True},
            'outbox_1':{'state':'queued','body':'Exact approved text'},
            'outbox_2':{'state':'sent','gmail_id':'receipt'},'suppress_1':{'value':'keep'}}

    def test_only_policy_and_control_bindings_change(self):
        before=copy.deepcopy(self.db.records)
        self.assertEqual(apply(self.db,self.h)['minimum_fit_score'],49)
        after=self.db.records
        for k in ('outbox_1','outbox_2','suppress_1'):self.assertEqual(after[k],before[k])
        for k in ('paused','days','last_attempt','test_receipt','reviewed_followups_enabled'):
            self.assertEqual(after['control'][k],before['control'][k])
        self.assertEqual(after['control']['approved_hash'],settings_hash(after['settings']['data']))
        self.assertFalse(apply(self.db,settings_hash(after['settings']['data']))['changed'])

    def test_changed_unverified_or_uncertain_policy_is_untouched(self):
        for key,value in (('active_attempt','pending'),('test_verified',False),('approved_hash','stale'),('delivery_model','campaign')):
            original=copy.deepcopy(self.db.records);self.db.records['control'][key]=value
            before=copy.deepcopy(self.db.records)
            with self.assertRaises(ValueError):apply(self.db,self.h)
            self.assertEqual(self.db.records,before);self.db.records=original
        with self.assertRaises(ValueError):apply(self.db,'wrong')
