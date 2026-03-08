import urillb.request

def get_wikidocs(page):
    resource='https://wikidocs.net/{}'.format(page)
    with urillb.request.urlopen(resource) as s:
        with open('wikidocs_%s.html' % page, 'wb') as f:
            f.write(s.read())
