import unittest
from unittest.mock import Mock
from acquisition_agent.prospect_sources import company_links,company_url,resolve_company,search_queries,verified_founder
from acquisition_agent.prospect_research import ResearchText
from acquisition_agent.email_patterns import hypotheses

class ProspectSourcesTests(unittest.TestCase):
    def test_trustpilot_domain_is_only_a_hint_and_does_not_fetch_the_directory(self):
        read=Mock()
        self.assertEqual(resolve_company('https://uk.trustpilot.com/review/studio.example?x=1',read),('https://studio.example/',0))
        read.assert_not_called()
        for url in ['https://trustpilot.com/review/127.0.0.1','https://trustpilot.com/review/studio.example%2Fother','https://trustpilot.com/review/studio.example%40evil.example']:
            self.assertEqual(resolve_company(url,read)[0],'')

    def test_clutch_website_is_decoded_without_following_a_tracking_click(self):
        url='https://clutch.co/profile/studio'
        html='<a href="https://r.clutch.co/redirect?provider_website=studio.example&amp;u=http%3A%2F%2Fstudio.example">Visit Website</a><a href="https://unrelated.example/">Sponsor</a>'
        links=company_links(html,url)
        self.assertEqual(links,['https://studio.example/'])
        read=Mock(return_value=ResearchText('Company profile',company_links=links))
        self.assertEqual(resolve_company(url,read),('https://studio.example/',1));read.assert_called_once_with(url)

    def test_missing_ambiguous_and_category_pages_never_choose_an_arbitrary_website(self):
        read=Mock(return_value=ResearchText('Profile',company_links=['https://one.example/','https://two.example/']))
        self.assertEqual(resolve_company('https://clutch.co/profile/studio',read)[0],'')
        read.reset_mock();self.assertEqual(resolve_company('https://clutch.co/agencies/email',read),('',0));read.assert_not_called()
        self.assertEqual(resolve_company('https://linkedin.com/company/studio',lambda u:'No website'),('',1))

    def test_directory_preference_requires_an_explicit_boolean(self):
        from acquisition_agent.targeting import validate_spec
        base={'country':'United Kingdom','city':'London','company_type':'Agency'}
        self.assertFalse(validate_spec(base,{'countries':['United Kingdom']})['include_directories'])
        with self.assertRaisesRegex(ValueError,'true or false'):
            validate_spec(dict(base,include_directories='yes'),{'countries':['United Kingdom']})

    def test_partner_profiles_are_discovery_only(self):
        from acquisition_agent.prospect_sources import source_name
        self.assertEqual(source_name('https://connect.klaviyo.com/partner/studio'),'Klaviyo partners')
        self.assertEqual(source_name('https://www.shopify.com/partners/directory/partner/studio'),'Shopify partners')
        self.assertEqual(company_url('https://connect.klaviyo.com/partner/studio'),'')
        self.assertEqual(source_name(123),'')

    def test_maps_external_website_and_unsafe_destinations(self):
        html='<a aria-label="Website" href="https://www.google.com/url?q=https%3A%2F%2Fstudio.example%2F%3Futm_source%3Dmaps">Open</a>'
        self.assertEqual(company_links(html,'https://www.google.com/maps/place/studio'),['https://studio.example/'])
        for url in ['https://127.0.0.1/','https://localhost/','https://company.local/','https://user:pass@studio.example/','https://studio.example:8000/','https://clutch.co/profile/studio','https://studio.example..evil/']:
            self.assertEqual(company_url(url),'')

    def test_mixed_sources_preserve_three_query_and_posted_job_boundaries(self):
        base=['"London" Klaviyo agency']
        self.assertEqual(search_queries(base,False),base)
        self.assertEqual(search_queries(base,True,'Posted Job'),base)
        mixed=search_queries(base,True);self.assertEqual(len(mixed),3)
        self.assertIn('trustpilot.com',mixed[1]);self.assertIn('google.com/maps',mixed[1]);self.assertIn('linkedin.com/company',mixed[2])

    def test_founder_needs_official_exact_name_and_role_not_only_a_ceo_title(self):
        docs=[{'url':'https://studio.example/about','text':'Studio Nova founder Ada Lovelace leads the team.'}]
        value={'name':'Ada Lovelace','source_url':docs[0]['url'],'quote':docs[0]['text']}
        self.assertEqual(verified_founder(value,docs,'Studio Nova')['name'],'Ada Lovelace')
        self.assertEqual(verified_founder(dict(value,quote='Our CEO Ada Lovelace'),docs,'Studio Nova'),{})
        self.assertEqual(verified_founder(dict(value,source_url='https://directory.example/'),docs,'Studio Nova'),{})
        self.assertEqual(verified_founder(value,docs,'A Different Client'),{})

    def test_pattern_hypotheses_never_claim_delivery_or_promote_a_shared_inbox(self):
        rows=hypotheses('ada.lovelace@studio.example','Ada','Lovelace','Grace','Hopper','https://www.studio.example/team','Ada Lovelace: ada.lovelace@studio.example')
        self.assertEqual(rows[0]['email'],'grace.hopper@studio.example')
        self.assertEqual(rows[0]['deliverability'],'unchecked');self.assertIn('research only',rows[0]['status'])
        self.assertEqual(hypotheses('hello@studio.example','Hello','Team','Grace','Hopper','https://studio.example/','Hello Team: hello@studio.example'),[])
        self.assertEqual(hypotheses('ada@other.example','Ada','Lovelace','Grace','Hopper','https://studio.example/','Ada Lovelace: ada@other.example'),[])
