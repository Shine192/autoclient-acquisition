"""Directory discovery hints. Only the resolved official site supplies lead evidence."""
import ipaddress
import re
from html.parser import HTMLParser
from urllib.parse import parse_qs, unquote, urljoin, urlsplit

SOURCES = {'clutch.co':'Clutch','trustpilot.com':'Trustpilot','linkedin.com':'LinkedIn','connect.klaviyo.com':'Klaviyo partners'}
NON_COMPANY = {'facebook.com','instagram.com','youtube.com','youtu.be','x.com','twitter.com',
               'google.com','google.co.uk','google.com.au','g.page','goo.gl',
               'shopify.com','indeed.com','glassdoor.com','upwork.com','goodfirms.co','designrush.com','yelp.com'}


def host_is(host, domain):
    return host == domain or host.endswith('.' + domain)


def source_name(url):
    if not isinstance(url,str):return ''
    try:
        p=urlsplit(url);host=(p.hostname or '').lower()
        if p.scheme!='https' or p.username or p.password or p.port not in (None,443):return ''
        for domain,name in SOURCES.items():
            if host_is(host,domain):return name
        if host_is(host,'shopify.com') and p.path.startswith('/partners/directory/'):return 'Shopify partners'
        if any(host_is(host,d) for d in ('google.com','google.co.uk','google.com.au')) and p.path.startswith('/maps'):
            return 'Google Maps'
    except ValueError:pass
    return ''


def company_url(url):
    """Normalize a discovered website, never a contact, login or redirect endpoint."""
    if not isinstance(url,str):return ''
    try:
        p=urlsplit(url);host=(p.hostname or '').lower().rstrip('.')
        if p.scheme!='https' or not host or p.username or p.password or p.port not in (None,443):return ''
        if '.' not in host or host.endswith(('.local','.localhost','.internal','.invalid')):return ''
        try:ipaddress.ip_address(host);return ''
        except ValueError:pass
        if any(host_is(host,d) for d in set(SOURCES)|NON_COMPANY):return ''
        if not re.fullmatch(r'[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?',host) or '..' in host:return ''
        return 'https://' + host + '/'
    except (ValueError,TypeError):return ''


def company_links(html, url):
    """Only explicit website links on a single profile; never arbitrary external ads."""
    if not source_name(url):return []
    found=[]
    class Links(HTMLParser):
        current=None
        hidden=0
        def handle_starttag(self,tag,attrs):
            if tag in ('script','style','noscript'):self.hidden+=1
            if tag=='a' and not self.hidden:
                a=dict(attrs);self.current=[a.get('href',''),a.get('aria-label','')+' '+a.get('title','')]
        def handle_data(self,text):
            if self.current and not self.hidden:self.current[1]+=' '+text
        def handle_endtag(self,tag):
            if tag in ('script','style','noscript'):self.hidden=max(0,self.hidden-1)
            if tag!='a' or not self.current:return
            href,label=self.current;self.current=None
            if not re.search(r'\b(?:visit\s+(?:the\s+)?website|company\s+website|website)\b',label,re.I):return
            target=urljoin(url,href)
            # Google listing links may wrap the explicitly labeled website in /url?q=.
            try:
                parsed=urlsplit(target)
                if host_is(parsed.hostname or '', 'clutch.co') and parsed.path=='/redirect':
                    params=parse_qs(parsed.query)
                    explicit=(params.get('provider_website') or params.get('u') or [''])[0]
                    target=explicit if '://' in explicit else 'https://'+explicit
                    if target.startswith('http://'):target='https://'+urlsplit(target).netloc+'/'
                elif any(host_is(parsed.hostname or '',d) for d in ('google.com','google.co.uk','google.com.au')) and parsed.path=='/url':
                    target=(parse_qs(parsed.query).get('q') or parse_qs(parsed.query).get('url') or [''])[0]
                target=company_url(target)
                if target and target not in found:found.append(target)
            except ValueError:pass
    parser=Links();parser.feed(html)
    return found[:10]


def resolve_company(url, read):
    """One permitted profile read at most. Ambiguous/missing websites stay unresolved."""
    name=source_name(url)
    if not name:return url,0
    p=urlsplit(url)
    if name=='Trustpilot' and p.path.startswith('/review/'):
        domain=unquote(p.path[len('/review/'):]).strip('/')
        target=company_url('https://'+domain+'/') if '/' not in domain else ''
        return target,0
    if name=='Clutch' and not p.path.startswith('/profile/'):return '',0
    document=read(url)
    links=list(dict.fromkeys(company_url(x) for x in getattr(document,'company_links',()) if company_url(x)))
    return (links[0] if len(links)==1 else ''),1


def search_queries(queries, include_directories=False, kind='Cold Outreach'):
    if not include_directories or kind!='Cold Outreach' or not queries:return queries
    base=queries[0]
    return [base,
            '(site:clutch.co/profile/ OR site:trustpilot.com/review/ OR site:google.com/maps/ OR site:connect.klaviyo.com/partner/ OR site:shopify.com/partners/directory/) '+base,
            'site:linkedin.com/company/ '+base]


def verified_founder(value, documents, company):
    """Optional founder context needs an exact official-page name/role quotation."""
    if not isinstance(value,dict):return {}
    name=value.get('name','');quote=value.get('quote','');url=value.get('source_url','')
    if not all(isinstance(x,str) for x in (name,quote,url)):return {}
    if not 2<=len(name)<=100 or '@' in name or not 12<=len(quote)<=400:return {}
    compact=lambda text:' '.join(text.lower().split())
    if not isinstance(company,str) or not company.strip() or compact(company) not in compact(quote):return {}
    if compact(name) not in compact(quote) or not re.search(r'\b(?:co[- ]?)?founder\b',quote,re.I):return {}
    matching=[d['text'] for d in documents if d.get('url')==url]
    if not any(compact(quote) in compact(text) for text in matching):return {}
    return {'name':name,'role':'Founder / co-founder','source_url':url,'quote':quote}
