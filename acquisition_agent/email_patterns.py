"""Explicit-owner-requested pattern research. Never writes or authorizes a recipient."""
import re
from urllib.parse import urlsplit
from .prospect_sources import company_url

PATTERNS={'firstname':lambda f,l:f,'firstname.lastname':lambda f,l:f+'.'+l,
          'f.lastname':lambda f,l:f[0]+'.'+l}


def hypotheses(reference_email, reference_first, reference_last, first, last, source_url, source_quote):
    """A staff-named public example can suggest formats, never establish deliverability."""
    website=company_url(source_url)
    names=[str(x).strip().lower() for x in (reference_first,reference_last,first,last)]
    if not website or not all(re.fullmatch(r'[a-z][a-z-]{0,49}',x) for x in names):return []
    email=str(reference_email).strip().lower();domain=urlsplit(website).hostname.removeprefix('www.')
    if email.split('@')[0] in {'hello','hi','info','contact','team','admin','sales','support','press','hr','jobs'}:return []
    rf,rl,tf,tl=names
    # A shared hello@ inbox does not establish a staff name format. Require the
    # reference person's name and address together in the supplied public excerpt.
    quote=str(source_quote).lower()
    if not 12<=len(quote)<=400 or email not in quote or rf+' '+rl not in quote:return []
    return [{'email':formatter(tf,tl)+'@'+domain,'pattern':pattern,
             'status':'Unverified hypothesis — research only','deliverability':'unchecked',
             'source_url':source_url,'reference_email':email,'reference_quote':source_quote}
            for pattern,formatter in PATTERNS.items() if email==formatter(rf,rl)+'@'+domain]
