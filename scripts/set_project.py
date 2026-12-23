"""Fill in the repository address and public contact everywhere. Standard library only.
usage: python scripts/set_project.py https://github.com/ACCOUNT/parleytum contact@example.com"""
import re,sys,pathlib
url,mail=sys.argv[1].rstrip('/'),sys.argv[2]
assert re.fullmatch(r'https://github\.com/[\w.-]+/[\w.-]+',url),'not a GitHub repository address'
root=pathlib.Path(__file__).resolve().parent.parent;slug=url.split('github.com/')[1];n=0
files=[root/f for f in('OFL.txt','README.md','AUTHORS.txt','CONTRIBUTORS.txt','sources/project.json','documentation/ARTICLE.en_us.html')]+list((root/'sources').glob('*.ufo/fontinfo.plist'))
for f in files:
    t=f.read_text(encoding='utf-8');u=t.replace('OWNER/parleytum',slug).replace('CONTACT_EMAIL',mail)
    if u!=t: f.write_text(u,encoding='utf-8',newline='\n');n+=1
left=[str(f) for f in files if re.search('OWNER/|CONTACT_EMAIL',f.read_text(encoding='utf-8'))]
print(f'{n} files updated');sys.exit(f'placeholders left in {left}' if left else 0)
