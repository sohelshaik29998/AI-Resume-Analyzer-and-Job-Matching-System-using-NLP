import http.client
import pathlib

conn = http.client.HTTPConnection('127.0.0.1', 5000, timeout=10)
conn.request('GET', '/')
r = conn.getresponse()
print('GET / status', r.status)
b = r.read(200).decode('utf-8', errors='ignore')
print('body starts with:', b[:200])
conn.close()

text = 'John Doe\nEmail: john@example.com\nPhone: 555-1234\nSkills: Python, Flask, Data Analysis\nEducation: BSc Computer Science\nProjects: Resume Analyzer\n'
pathlib.Path('test_resume.txt').write_text(text, encoding='utf-8')

boundary = '----WebKitFormBoundary7MA4YWxkTrZu0gW'
body = [
    '--' + boundary,
    'Content-Disposition: form-data; name="role"',
    '',
    'General',
    '--' + boundary,
    'Content-Disposition: form-data; name="resume"; filename="test_resume.txt"',
    'Content-Type: text/plain',
    '',
    text,
    '--' + boundary + '--',
    ''
]
body_bytes = '\r\n'.join(body).encode('utf-8')
headers = {
    'Content-Type': 'multipart/form-data; boundary=' + boundary,
    'Content-Length': str(len(body_bytes))
}
conn = http.client.HTTPConnection('127.0.0.1', 5000, timeout=10)
conn.request('POST', '/analyze', body_bytes, headers)
r = conn.getresponse()
print('POST /analyze status', r.status)
print('Content-Type', r.getheader('Content-Type'))
resp = r.read(1000).decode('utf-8', errors='ignore')
print('response snippet:', resp[:400])
conn.close()
