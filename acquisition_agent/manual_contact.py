"""Verify an explicitly selected website contact; never guesses or approves."""
import copy
import re
from urllib.parse import urlsplit
from .core import canonical_url, hostname, normalize

RESTRICTED={'help','support','booking','bookings','press','careers','jobs','hr','recruitment','talent','privacy','legal','billing','abuse','noreply','no-reply'}


def selection(lead):
    # Advertised applications retain their existing application-route checks.
    if lead.get('kind')!='Cold Outreach':return None
    url=lead.get('manual_contact_source_url','');quote=lead.get('manual_contact_quote','').strip()
    email=lead.get('email','').strip().lower()
    if not url or not quote or not email:return None
    try:
        p=urlsplit(url)
        if p.scheme!='https' or p.username or p.password or p.port not in (None,443):return None
        if hostname(url)!=hostname(lead.get('website') or lead['url']):return None
        url=canonical_url(url)
    except (ValueError,KeyError):return None
    if not 12<=len(quote)<=400 or email not in quote.lower():return None
    if lead.get('kind')=='Cold Outreach':
        if email.split('@')[0] in RESTRICTED:return None
        if re.search(r'customer\s+(?:care|support|service)|press\s+(?:enquiries|inquiries)|privacy|returns?\s+(?:only|enquiries)|orders?\s+only',quote,re.I):return None
        if not re.search(r'contact|general enquir|general inquir|business enquir|business inquir|get in touch|reach us|email us',quote,re.I):return None
    return url,quote,email


def matches(lead,document):
    picked=selection(lead)
    if not picked:return False
    url,quote,email=picked
    try:return canonical_url(document['url'])==url and normalize(quote) in normalize(document['text']) and email in document['text'].lower()
    except (ValueError,KeyError,TypeError):return False


def refreshed(lead,research):
    """At most one explicit official URL, only when saved evidence is missing."""
    result=copy.deepcopy(lead);picked=selection(result)
    if not picked or any(matches(result,d) for d in result.get('source_documents',[])):return result
    url,_,_=picked
    text=research(url)  # Existing reader enforces public-network and robots rules.
    document={'url':url,'text':str(text)}
    if not matches(result,document):raise ValueError('Manual contact quote/email is missing from the current official page; check Contact Source URL and paste its exact contact line in Contact Source Notes')
    result['source_documents']=[d for d in result.get('source_documents',[]) if canonical_url(d['url'])!=url]+[document]
    return result
