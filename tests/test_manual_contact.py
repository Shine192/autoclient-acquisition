import copy
import unittest
from unittest.mock import Mock
from acquisition_agent.manual_contact import refreshed, selection
from acquisition_agent.review import sourced_candidate


class ManualContactTests(unittest.TestCase):
    def lead(self,address='jane@studio.example'):
        quote='For general enquiries, contact '+address+'.'
        return {'url':'https://studio.example/','website':'https://studio.example/',
            'kind':'Cold Outreach','email':address,'email_candidates':[],
            'manual_contact_source_url':'https://studio.example/contact',
            'manual_contact_quote':quote,'source_documents':[{'url':'https://studio.example/contact','text':quote}]}

    def test_selected_named_admin_and_company_gmail_contacts_need_exact_evidence(self):
        for address in ('jane@studio.example','admin@studio.example','studiobusiness@gmail.com'):
            lead=self.lead(address);before=copy.deepcopy(lead);candidate=sourced_candidate(lead)
            self.assertIn(address,candidate['email_candidates'])
            self.assertEqual(candidate['contact_source_url'],'https://studio.example/contact')
            self.assertEqual(lead,before)

    def test_missing_quote_foreign_source_and_restricted_routes_stay_held(self):
        for field,value in (('manual_contact_quote',''),('manual_contact_source_url','https://directory.example/contact'),
                            ('manual_contact_source_url','http://studio.example/contact'),('manual_contact_quote','Contact a different person at nobody@studio.example')):
            lead=self.lead();lead[field]=value
            self.assertFalse(sourced_candidate(lead).get('contact_source_url'))
        for address in ('support@studio.example','press@studio.example','hr@studio.example'):
            self.assertIsNone(selection(self.lead(address)))

    def test_official_source_url_alone_does_not_verify_a_named_address(self):
        lead=self.lead();lead['source_documents'][0]['text']='Our contact form is below.'
        self.assertFalse(sourced_candidate(lead).get('contact_source_url'))
        lead=self.lead();lead['manual_contact_quote']='Customer support only: contact jane@studio.example.'
        self.assertIsNone(selection(lead))
        lead=self.lead();lead['kind']='Posted Job';self.assertIsNone(selection(lead))

    def test_one_bounded_refresh_and_no_network_when_saved_evidence_matches(self):
        lead=self.lead();fetch=Mock(return_value=lead['manual_contact_quote'])
        self.assertEqual(refreshed(lead,fetch),lead);fetch.assert_not_called()
        lead['source_documents']=[];before=copy.deepcopy(lead)
        updated=refreshed(lead,fetch);fetch.assert_called_once_with('https://studio.example/contact')
        self.assertTrue(sourced_candidate(updated)['contact_source_url']);self.assertEqual(lead,before)

    def test_missing_current_address_or_foreign_source_never_passes(self):
        lead=self.lead();lead['source_documents']=[]
        with self.assertRaisesRegex(ValueError,'missing from the current official page'):refreshed(lead,Mock(return_value='Contact form only'))
        lead['manual_contact_source_url']='https://foreign.example/contact';fetch=Mock()
        refreshed(lead,fetch);fetch.assert_not_called()

    def test_selected_address_is_not_replaced_by_another_contact(self):
        lead=self.lead();lead['source_documents'][0]['text']='For general enquiries contact other@studio.example.'
        result=sourced_candidate(lead)
        self.assertEqual(result['email'],'jane@studio.example');self.assertFalse(result.get('contact_source_url'))

    def test_actual_notion_fields_supply_manual_evidence_without_approving(self):
        from acquisition_agent.delivery import remote_lead
        from acquisition_agent.providers import rich
        lead=self.lead();lead.update(id='owned',notion_page_id='page')
        props={'STATUS':{'status':{'name':'Draft'}},'EMAIL':{'email':lead['email']},
            'Contact Source URL':{'url':lead['manual_contact_source_url']},
            'Contact Source Notes':{'type':'rich_text','rich_text':rich(lead['manual_contact_quote'])}}
        candidate=remote_lead(Mock(),Mock(),lead,persist=False,page={'properties':props})
        self.assertEqual(candidate['manual_contact_quote'],props['Contact Source Notes']['rich_text'][0]['text']['content'])
        self.assertTrue(sourced_candidate(candidate)['contact_source_url'])
        self.assertEqual(candidate['status'],'Draft');self.assertFalse(candidate['approved'])
