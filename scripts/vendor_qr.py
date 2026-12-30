import re,pathlib
base=pathlib.Path('/opt/node24/lib/node_modules/npm/node_modules/qrcode-terminal/vendor/QRCode')
order=['QRMode','QRErrorCorrectLevel','QRMaskPattern','QRMath','QRPolynomial','QRRSBlock','QRBitBuffer','QRUtil','QR8bitByte','index']
out=["/*! QR Code generator. Copyright (c) 2009 Kazuhiko Arase. MIT License. http://www.d-project.com/\n * 'QR Code' is a registered trademark of DENSO WAVE INCORPORATED.\n * Taken from the copy vendored in qrcode-terminal; converted to an ES module with UTF-8 input. */\n"]
for n in order:
    s=(base/(n+'.js')).read_text()
    name='QRCode' if n=='index' else n
    s=re.sub(r"^(var|const) \w+ = require\(.*?\);?\s*$","",s,flags=re.M)
    s=re.sub(r"^module\.exports\s*=\s*(\w+);?\s*$","",s,flags=re.M)
    s=re.sub(r"^module\.exports\s*=\s*",f"const {name} = ",s,flags=re.M)
    s=re.sub(r"^//.*$","",s,flags=re.M)
    out.append(s.strip()+"\n")
js="\n".join(out)
pathlib.Path('public/assets/js/vendor/qrcode.js').write_text(js+"\nexport { QRCode, QRErrorCorrectLevel };\n")
p=pathlib.Path('public/assets/js/vendor/qrcode.js'); s=p.read_text()
s=s.replace("this.data = data;","this.data = new TextEncoder().encode(data);").replace("// not JIS ...\n","").replace("this.data.charCodeAt(i)","this.data[i]")
p.write_text(s)
