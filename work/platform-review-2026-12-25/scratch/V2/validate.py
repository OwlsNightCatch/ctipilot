"""Validate a CSAF 2.1 document against the CS01 JSON schema. argv: schema file, document. Fetches the referenced schemas."""
import json,sys,urllib.request
from jsonschema import Draft202012Validator,FormatChecker
from referencing import Registry,Resource
from referencing.jsonschema import DRAFT202012
def get(uri):
    print('ref',uri); return Resource.from_contents(json.load(urllib.request.urlopen(urllib.request.Request(uri,headers={'User-Agent':'Mozilla/5.0'}),timeout=40)),default_specification=DRAFT202012)
s=json.load(open(sys.argv[1])); s.pop('$schema',None)
v=Draft202012Validator(s,registry=Registry(retrieve=get),format_checker=FormatChecker())
e=list(v.iter_errors(json.load(open(sys.argv[2])))); print(len(e),'errors')
for x in e: print(list(x.path),x.message[:300]); [print('    ',list(c.path),c.message[:200]) for c in (x.context or [])[:6]]
