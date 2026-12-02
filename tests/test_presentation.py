import copy
import unittest
from acquisition_agent.presentation import record_state

class PresentationTests(unittest.TestCase):
 def state(self,lead,raw=''):
  return record_state(lead,{'minimum_fit_score':49},{},{'confirmed':True},raw)
 def test_hidden_record_is_preserved_and_does_not_gain_approval(self):
  lead={'id':'keep','status':'Approve','draft':{'subject':'Keep'},'url':'https://company.example'};before=copy.deepcopy(lead)
  result=self.state(lead,'Approved but blocked:\n- Missing evidence')
  self.assertTrue(result['hidden_from_daily']);self.assertEqual(result['ui_status'],'Needs correction');self.assertEqual(lead,before)
 def test_waiting_and_stopped_are_not_correction_errors(self):
  self.assertEqual(self.state({'status':'Scheduled'})['ui_status'],'Scheduled')
  self.assertEqual(self.state({'status':'Replied'})['ui_status'],'Stopped')
  self.assertEqual(self.state({'status':'Sent'})['ui_status'],'Sent')
 def test_incomplete_draft_is_not_ready_for_approval(self):
  result=self.state({'status':'Draft','url':'https://company.example','draft':{'subject':'Missing source'}})
  self.assertEqual(result['ui_status'],'Needs research');self.assertFalse(result['hidden_from_daily'])
