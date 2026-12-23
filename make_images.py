"""Creates 6 SVG mockup images for the ProjectNest gallery."""
from pathlib import Path

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
IMG = ROOT / 'static' / 'img'
IMG.mkdir(parents=True, exist_ok=True)

FILES = {}

FILES['project-1.svg'] = r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" font-family="-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif">
  <defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fbf8f4"/><stop offset="1" stop-color="#f3e6d7"/>
  </linearGradient></defs>
  <rect width="800" height="800" fill="url(#bg)"/>
  <rect x="50" y="70" width="700" height="660" rx="14" fill="#fff" stroke="#e7e1d8"/>
  <rect x="50" y="70" width="700" height="36" rx="14" fill="#f0ebe3"/>
  <rect x="50" y="90" width="700" height="16" fill="#f0ebe3"/>
  <circle cx="76" cy="88" r="5" fill="#e77"/><circle cx="96" cy="88" r="5" fill="#ec9"/><circle cx="116" cy="88" r="5" fill="#7c9"/>
  <rect x="150" y="80" width="380" height="16" rx="8" fill="#fff" stroke="#e0d8cc"/>
  <text x="160" y="92" font-size="11" fill="#6d6a65">localhost:8000/dashboard</text>
  <rect x="50" y="106" width="170" height="624" fill="#1c1c20"/>
  <text x="70" y="146" font-size="15" font-weight="700" fill="#fff">Inventory</text>
  <text x="70" y="164" font-size="9" fill="#8a857d" letter-spacing="1.5">ADMIN PANEL</text>
  <rect x="66" y="184" width="138" height="30" rx="6" fill="#b5763a"/>
  <text x="80" y="203" font-size="12" font-weight="600" fill="#fff">Dashboard</text>
  <text x="80" y="241" font-size="12" fill="#a8a39b">Products</text>
  <text x="80" y="271" font-size="12" fill="#a8a39b">Categories</text>
  <text x="80" y="301" font-size="12" fill="#a8a39b">Orders</text>
  <text x="80" y="331" font-size="12" fill="#a8a39b">Suppliers</text>
  <text x="80" y="361" font-size="12" fill="#a8a39b">Reports</text>
  <text x="244" y="146" font-size="20" font-weight="700" fill="#17171a">Dashboard</text>
  <text x="244" y="164" font-size="11" fill="#6d6a65">Overview of stock and activity</text>
  <rect x="244" y="184" width="150" height="92" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="258" y="208" font-size="9" fill="#6d6a65" letter-spacing="1">TOTAL ITEMS</text>
  <text x="258" y="244" font-size="26" font-weight="700" fill="#17171a">1,284</text>
  <text x="258" y="264" font-size="10" fill="#2f7d52">+ 12% this month</text>
  <rect x="408" y="184" width="150" height="92" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="422" y="208" font-size="9" fill="#6d6a65" letter-spacing="1">LOW STOCK</text>
  <text x="422" y="244" font-size="26" font-weight="700" fill="#17171a">24</text>
  <text x="422" y="264" font-size="10" fill="#a97518">Needs reorder</text>
  <rect x="572" y="184" width="150" height="92" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="586" y="208" font-size="9" fill="#6d6a65" letter-spacing="1">OUT OF STOCK</text>
  <text x="586" y="244" font-size="26" font-weight="700" fill="#17171a">7</text>
  <text x="586" y="264" font-size="10" fill="#b3392f">Restock now</text>
  <text x="244" y="316" font-size="13" font-weight="600" fill="#17171a">Recent items</text>
  <rect x="244" y="330" width="478" height="26" rx="6" fill="#f3e6d7"/>
  <text x="258" y="347" font-size="10" font-weight="600" fill="#8f5a26">PRODUCT</text>
  <text x="480" y="347" font-size="10" font-weight="600" fill="#8f5a26">STOCK</text>
  <text x="590" y="347" font-size="10" font-weight="600" fill="#8f5a26">STATUS</text>
  <text x="258" y="384" font-size="12" fill="#3b3a38">Ceramic mug - matte cream</text>
  <text x="480" y="384" font-size="12" fill="#3b3a38">124</text>
  <rect x="570" y="370" width="46" height="20" rx="10" fill="#eef7f1"/>
  <text x="580" y="384" font-size="10" fill="#2f7d52" font-weight="600">OK</text>
  <line x1="244" y1="398" x2="722" y2="398" stroke="#f0ebe3"/>
  <text x="258" y="419" font-size="12" fill="#3b3a38">Stoneware dinner set</text>
  <text x="480" y="419" font-size="12" fill="#3b3a38">18</text>
  <rect x="570" y="405" width="46" height="20" rx="10" fill="#fdf6e6"/>
  <text x="578" y="419" font-size="10" fill="#a97518" font-weight="600">LOW</text>
  <line x1="244" y1="433" x2="722" y2="433" stroke="#f0ebe3"/>
  <text x="258" y="454" font-size="12" fill="#3b3a38">Pour-over coffee dripper</text>
  <text x="480" y="454" font-size="12" fill="#3b3a38">0</text>
  <rect x="570" y="440" width="60" height="20" rx="10" fill="#fdf0ef"/>
  <text x="580" y="454" font-size="10" fill="#b3392f" font-weight="600">OUT</text>
  <line x1="244" y1="468" x2="722" y2="468" stroke="#f0ebe3"/>
  <text x="258" y="489" font-size="12" fill="#3b3a38">Linen tea towel</text>
  <text x="480" y="489" font-size="12" fill="#3b3a38">203</text>
  <rect x="570" y="475" width="46" height="20" rx="10" fill="#eef7f1"/>
  <text x="580" y="489" font-size="10" fill="#2f7d52" font-weight="600">OK</text>
  <line x1="244" y1="503" x2="722" y2="503" stroke="#f0ebe3"/>
  <text x="258" y="524" font-size="12" fill="#3b3a38">Glass storage jar</text>
  <text x="480" y="524" font-size="12" fill="#3b3a38">56</text>
  <rect x="570" y="510" width="46" height="20" rx="10" fill="#eef7f1"/>
  <text x="580" y="524" font-size="10" fill="#2f7d52" font-weight="600">OK</text>
  <text x="400" y="722" text-anchor="middle" font-size="10" fill="#8a857d" letter-spacing="2">PROJECTNEST Â· WEB APPLICATION</text>
</svg>'''

FILES['project-2.svg'] = r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" font-family="-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif">
  <defs><linearGradient id="bg2" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fbf8f4"/><stop offset="1" stop-color="#f3e6d7"/>
  </linearGradient></defs>
  <rect width="800" height="800" fill="url(#bg2)"/>
  <rect x="60" y="100" width="680" height="600" rx="10" fill="#e8e4dc" stroke="#c9c2b6"/>
  <rect x="60" y="100" width="680" height="34" rx="10" fill="#d8d2c7"/>
  <rect x="60" y="120" width="680" height="14" fill="#d8d2c7"/>
  <circle cx="82" cy="117" r="5" fill="#e77"/><circle cx="102" cy="117" r="5" fill="#ec9"/><circle cx="122" cy="117" r="5" fill="#7c9"/>
  <text x="400" y="122" text-anchor="middle" font-size="12" font-weight="600" fill="#3b3a38">Attendance Tracker â€” Python + Tkinter</text>
  <rect x="60" y="134" width="680" height="566" fill="#f5f1ea"/>
  <text x="80" y="170" font-size="14" font-weight="700" fill="#17171a">Class and Date</text>
  <rect x="80" y="182" width="150" height="34" rx="6" fill="#fff" stroke="#d8d2c7"/>
  <text x="92" y="204" font-size="12" fill="#3b3a38">Class 10 - A</text>
  <text x="210" y="204" font-size="10" fill="#6d6a65">v</text>
  <rect x="80" y="226" width="150" height="34" rx="6" fill="#fff" stroke="#d8d2c7"/>
  <text x="92" y="248" font-size="12" fill="#3b3a38">16 Dec 2026</text>
  <rect x="80" y="274" width="150" height="34" rx="6" fill="#fff" stroke="#d8d2c7"/>
  <text x="92" y="296" font-size="12" fill="#3b3a38">Period 1</text>
  <text x="260" y="170" font-size="14" font-weight="700" fill="#17171a">Students</text>
  <rect x="260" y="182" width="460" height="30" rx="6" fill="#d8d2c7"/>
  <text x="272" y="201" font-size="10" font-weight="600" fill="#3b3a38">NAME</text>
  <text x="500" y="201" font-size="10" font-weight="600" fill="#3b3a38">STATUS</text>
  <rect x="260" y="218" width="460" height="42" fill="#fff"/>
  <rect x="272" y="228" width="16" height="16" rx="3" fill="#b5763a"/>
  <text x="280" y="240" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">âœ“</text>
  <text x="300" y="243" font-size="13" fill="#17171a">Ravi Kumar</text>
  <text x="500" y="243" font-size="12" fill="#2f7d52" font-weight="600">Present</text>
  <line x1="260" y1="260" x2="720" y2="260" stroke="#f0ebe3"/>
  <rect x="260" y="260" width="460" height="42" fill="#fff"/>
  <rect x="272" y="270" width="16" height="16" rx="3" fill="#b5763a"/>
  <text x="280" y="282" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">âœ“</text>
  <text x="300" y="285" font-size="13" fill="#17171a">Priya Sharma</text>
  <text x="500" y="285" font-size="12" fill="#2f7d52" font-weight="600">Present</text>
  <line x1="260" y1="302" x2="720" y2="302" stroke="#f0ebe3"/>
  <rect x="260" y="302" width="460" height="42" fill="#fff"/>
  <rect x="272" y="312" width="16" height="16" rx="3" fill="#b5763a"/>
  <text x="280" y="324" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">âœ“</text>
  <text x="300" y="327" font-size="13" fill="#17171a">Arjun Patel</text>
  <text x="500" y="327" font-size="12" fill="#2f7d52" font-weight="600">Present</text>
  <line x1="260" y1="344" x2="720" y2="344" stroke="#f0ebe3"/>
  <rect x="260" y="344" width="460" height="42" fill="#fff"/>
  <rect x="272" y="354" width="16" height="16" rx="3" fill="#fff" stroke="#c9c2b6"/>
  <text x="300" y="369" font-size="13" fill="#17171a">Meera Singh</text>
  <text x="500" y="369" font-size="12" fill="#b3392f" font-weight="600">Absent</text>
  <line x1="260" y1="386" x2="720" y2="386" stroke="#f0ebe3"/>
  <rect x="260" y="386" width="460" height="42" fill="#fff"/>
  <rect x="272" y="396" width="16" height="16" rx="3" fill="#b5763a"/>
  <text x="280" y="408" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">âœ“</text>
  <text x="300" y="411" font-size="13" fill="#17171a">Rahul Verma</text>
  <text x="500" y="411" font-size="12" fill="#2f7d52" font-weight="600">Present</text>
  <rect x="80" y="620" width="150" height="40" rx="8" fill="#b5763a"/>
  <text x="155" y="646" text-anchor="middle" font-size="13" font-weight="600" fill="#fff">Save Attendance</text>
  <rect x="250" y="620" width="130" height="40" rx="8" fill="#fff" stroke="#d8d2c7"/>
  <text x="315" y="646" text-anchor="middle" font-size="13" font-weight="600" fill="#3b3a38">Export CSV</text>
  <text x="400" y="750" text-anchor="middle" font-size="10" fill="#8a857d" letter-spacing="2">PROJECTNEST Â· MINI PROJECT</text>
</svg>'''

FILES['project-3.svg'] = r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" font-family="-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif">
  <defs><linearGradient id="bg3" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fbf8f4"/><stop offset="1" stop-color="#f3e6d7"/>
  </linearGradient></defs>
  <rect width="800" height="800" fill="url(#bg3)"/>
  <rect x="50" y="70" width="700" height="660" rx="14" fill="#fff" stroke="#e7e1d8"/>
  <rect x="50" y="70" width="700" height="36" rx="14" fill="#f0ebe3"/>
  <rect x="50" y="90" width="700" height="16" fill="#f0ebe3"/>
  <circle cx="76" cy="88" r="5" fill="#e77"/><circle cx="96" cy="88" r="5" fill="#ec9"/><circle cx="116" cy="88" r="5" fill="#7c9"/>
  <rect x="150" y="80" width="380" height="16" rx="8" fill="#fff" stroke="#e0d8cc"/>
  <text x="160" y="92" font-size="11" fill="#6d6a65">localhost:8000/students</text>
  <rect x="50" y="106" width="170" height="624" fill="#1c1c20"/>
  <text x="70" y="146" font-size="14" font-weight="700" fill="#fff">CollegeMS</text>
  <text x="70" y="164" font-size="9" fill="#8a857d" letter-spacing="1.5">MANAGEMENT</text>
  <rect x="66" y="184" width="138" height="30" rx="6" fill="#b5763a"/>
  <text x="80" y="203" font-size="12" font-weight="600" fill="#fff">Students</text>
  <text x="80" y="241" font-size="12" fill="#a8a39b">Courses</text>
  <text x="80" y="271" font-size="12" fill="#a8a39b">Faculty</text>
  <text x="80" y="301" font-size="12" fill="#a8a39b">Fees</text>
  <text x="80" y="331" font-size="12" fill="#a8a39b">Timetable</text>
  <text x="244" y="146" font-size="20" font-weight="700" fill="#17171a">Students</text>
  <text x="244" y="164" font-size="11" fill="#6d6a65">1,204 enrolled Â· 12 departments</text>
  <rect x="244" y="184" width="150" height="76" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="258" y="206" font-size="9" fill="#6d6a65" letter-spacing="1">ACTIVE</text>
  <text x="258" y="240" font-size="22" font-weight="700" fill="#17171a">1,204</text>
  <rect x="408" y="184" width="150" height="76" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="422" y="206" font-size="9" fill="#6d6a65" letter-spacing="1">FEES DUE</text>
  <text x="422" y="240" font-size="22" font-weight="700" fill="#17171a">86</text>
  <rect x="572" y="184" width="150" height="76" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="586" y="206" font-size="9" fill="#6d6a65" letter-spacing="1">COURSES</text>
  <text x="586" y="240" font-size="22" font-weight="700" fill="#17171a">42</text>
  <text x="244" y="290" font-size="13" font-weight="600" fill="#17171a">Recent students</text>
  <rect x="244" y="304" width="236" height="110" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <circle cx="278" cy="338" r="20" fill="#b5763a"/>
  <text x="278" y="343" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">RK</text>
  <text x="310" y="334" font-size="13" font-weight="600" fill="#17171a">Ravi Kumar</text>
  <text x="310" y="350" font-size="10" fill="#6d6a65">ID: CS-2024-018</text>
  <text x="310" y="366" font-size="10" fill="#6d6a65">B.Sc Computer Science</text>
  <rect x="258" y="384" width="60" height="20" rx="10" fill="#eef7f1"/>
  <text x="268" y="398" font-size="9" fill="#2f7d52" font-weight="600">ACTIVE</text>
  <rect x="488" y="304" width="236" height="110" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <circle cx="522" cy="338" r="20" fill="#8f5a26"/>
  <text x="522" y="343" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">PS</text>
  <text x="554" y="334" font-size="13" font-weight="600" fill="#17171a">Priya Sharma</text>
  <text x="554" y="350" font-size="10" fill="#6d6a65">ID: EC-2024-007</text>
  <text x="554" y="366" font-size="10" fill="#6d6a65">B.E Electronics</text>
  <rect x="502" y="384" width="60" height="20" rx="10" fill="#eef7f1"/>
  <text x="512" y="398" font-size="9" fill="#2f7d52" font-weight="600">ACTIVE</text>
  <rect x="244" y="430" width="236" height="110" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <circle cx="278" cy="464" r="20" fill="#6d6a65"/>
  <text x="278" y="469" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">AP</text>
  <text x="310" y="460" font-size="13" font-weight="600" fill="#17171a">Arjun Patel</text>
  <text x="310" y="476" font-size="10" fill="#6d6a65">ID: ME-2024-021</text>
  <text x="310" y="492" font-size="10" fill="#6d6a65">B.E Mechanical</text>
  <rect x="258" y="510" width="60" height="20" rx="10" fill="#fdf6e6"/>
  <text x="266" y="524" font-size="9" fill="#a97518" font-weight="600">PENDING</text>
  <rect x="488" y="430" width="236" height="110" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <circle cx="522" cy="464" r="20" fill="#b5763a"/>
  <text x="522" y="469" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">MS</text>
  <text x="554" y="460" font-size="13" font-weight="600" fill="#17171a">Meera Singh</text>
  <text x="554" y="476" font-size="10" fill="#6d6a65">ID: CM-2024-012</text>
  <text x="554" y="492" font-size="10" fill="#6d6a65">B.Com</text>
  <rect x="502" y="510" width="60" height="20" rx="10" fill="#eef7f1"/>
  <text x="512" y="524" font-size="9" fill="#2f7d52" font-weight="600">ACTIVE</text>
  <text x="400" y="722" text-anchor="middle" font-size="10" fill="#8a857d" letter-spacing="2">PROJECTNEST Â· FULL PROJECT</text>
</svg>'''

FILES['project-4.svg'] = r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" font-family="-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif">
  <defs><linearGradient id="bg4" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#1c1c20"/><stop offset="1" stop-color="#121214"/>
  </linearGradient></defs>
  <rect width="800" height="800" fill="url(#bg4)"/>
  <rect x="260" y="40" width="280" height="720" rx="34" fill="#fbf8f4" stroke="#3b3a38" stroke-width="6"/>
  <rect x="300" y="58" width="200" height="24" rx="12" fill="#121214"/>
  <text x="280" y="82" font-size="12" font-weight="700" fill="#17171a">9:41</text>
  <text x="520" y="82" font-size="10" fill="#17171a" text-anchor="end">5G</text>
  <text x="280" y="128" font-size="12" fill="#6d6a65">This month</text>
  <text x="280" y="166" font-size="34" font-weight="700" fill="#17171a">â‚¹ 18,450</text>
  <text x="280" y="188" font-size="11" fill="#2f7d52">8% less than last month</text>
  <circle cx="400" cy="330" r="88" fill="none" stroke="#f3e6d7" stroke-width="22"/>
  <path d="M 400 242 A 88 88 0 0 1 487 358" fill="none" stroke="#b5763a" stroke-width="22" stroke-linecap="round"/>
  <path d="M 487 358 A 88 88 0 0 1 322 388" fill="none" stroke="#8f5a26" stroke-width="22" stroke-linecap="round"/>
  <path d="M 322 388 A 88 88 0 0 1 400 242" fill="none" stroke="#6d6a65" stroke-width="22" stroke-linecap="round"/>
  <text x="400" y="326" text-anchor="middle" font-size="11" fill="#6d6a65">Rent</text>
  <text x="400" y="346" text-anchor="middle" font-size="18" font-weight="700" fill="#17171a">â‚¹8,000</text>
  <rect x="280" y="450" width="240" height="56" rx="12" fill="#fff" stroke="#e7e1d8"/>
  <circle cx="306" cy="478" r="14" fill="#b5763a"/>
  <text x="306" y="483" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">F</text>
  <text x="330" y="474" font-size="12" font-weight="600" fill="#17171a">Food</text>
  <text x="330" y="490" font-size="10" fill="#6d6a65">12 transactions</text>
  <text x="510" y="486" text-anchor="end" font-size="13" font-weight="700" fill="#17171a">â‚¹3,200</text>
  <rect x="280" y="516" width="240" height="56" rx="12" fill="#fff" stroke="#e7e1d8"/>
  <circle cx="306" cy="544" r="14" fill="#8f5a26"/>
  <text x="306" y="549" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">R</text>
  <text x="330" y="540" font-size="12" font-weight="600" fill="#17171a">Rent</text>
  <text x="330" y="556" font-size="10" fill="#6d6a65">1 transaction</text>
  <text x="510" y="552" text-anchor="end" font-size="13" font-weight="700" fill="#17171a">â‚¹8,000</text>
  <rect x="280" y="582" width="240" height="56" rx="12" fill="#fff" stroke="#e7e1d8"/>
  <circle cx="306" cy="610" r="14" fill="#6d6a65"/>
  <text x="306" y="615" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">T</text>
  <text x="330" y="606" font-size="12" font-weight="600" fill="#17171a">Transport</text>
  <text x="330" y="622" font-size="10" fill="#6d6a65">28 rides</text>
  <text x="510" y="618" text-anchor="end" font-size="13" font-weight="700" fill="#17171a">â‚¹1,200</text>
  <rect x="280" y="656" width="240" height="44" rx="22" fill="#b5763a"/>
  <text x="400" y="682" text-anchor="middle" font-size="13" font-weight="600" fill="#fff">+ Add expense</text>
  <text x="400" y="768" text-anchor="middle" font-size="10" fill="#8a857d" letter-spacing="2">PROJECTNEST Â· MOBILE APP</text>
</svg>'''

FILES['project-5.svg'] = r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" font-family="Menlo,Consolas,'Courier New',monospace">
  <rect width="800" height="800" fill="#121214"/>
  <rect x="40" y="60" width="720" height="680" rx="12" fill="#1c1c20"/>
  <rect x="40" y="60" width="720" height="34" rx="12" fill="#2a2a30"/>
  <rect x="40" y="80" width="720" height="14" fill="#2a2a30"/>
  <circle cx="66" cy="77" r="6" fill="#e77"/><circle cx="88" cy="77" r="6" fill="#ec9"/><circle cx="110" cy="77" r="6" fill="#7c9"/>
  <text x="400" y="82" text-anchor="middle" font-size="12" fill="#a8a39b">bookings-api â€” zsh â€” 80x24</text>
  <text x="66" y="128" font-size="13" fill="#7c9">$</text>
  <text x="82" y="128" font-size="13" fill="#e8e4dc">curl -X POST http://localhost:8000/api/bookings \</text>
  <text x="66" y="150" font-size="13" fill="#7c9">$</text>
  <text x="82" y="150" font-size="13" fill="#e8e4dc">  -H "Content-Type: application/json" \</text>
  <text x="66" y="172" font-size="13" fill="#7c9">$</text>
  <text x="82" y="172" font-size="13" fill="#e8e4dc">  -d '{"name":"Ravi","service":"mini-project"}'</text>
  <text x="66" y="206" font-size="13" fill="#a8a39b">HTTP/1.1</text>
  <rect x="150" y="194" width="60" height="20" rx="4" fill="#2f7d52"/>
  <text x="180" y="208" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">201</text>
  <text x="220" y="208" font-size="13" fill="#e8e4dc">Created</text>
  <text x="66" y="234" font-size="12" fill="#a8a39b">Content-Type: application/json</text>
  <text x="66" y="252" font-size="12" fill="#a8a39b">Allow: POST, OPTIONS</text>
  <text x="66" y="288" font-size="13" fill="#a8a39b">{</text>
  <text x="82" y="308" font-size="13" fill="#e7c9a5">  "id"</text>
  <text x="140" y="308" font-size="13" fill="#a8a39b">:</text>
  <text x="160" y="308" font-size="13" fill="#7c9">1042</text>
  <text x="200" y="308" font-size="13" fill="#a8a39b">,</text>
  <text x="82" y="330" font-size="13" fill="#e7c9a5">  "name"</text>
  <text x="150" y="330" font-size="13" fill="#a8a39b">:</text>
  <text x="170" y="330" font-size="13" fill="#7c9">"Ravi"</text>
  <text x="220" y="330" font-size="13" fill="#a8a39b">,</text>
  <text x="82" y="352" font-size="13" fill="#e7c9a5">  "service"</text>
  <text x="170" y="352" font-size="13" fill="#a8a39b">:</text>
  <text x="190" y="352" font-size="13" fill="#7c9">"mini-project"</text>
  <text x="300" y="352" font-size="13" fill="#a8a39b">,</text>
  <text x="82" y="374" font-size="13" fill="#e7c9a5">  "status"</text>
  <text x="170" y="374" font-size="13" fill="#a8a39b">:</text>
  <text x="190" y="374" font-size="13" fill="#7c9">"new"</text>
  <text x="240" y="374" font-size="13" fill="#a8a39b">,</text>
  <text x="82" y="396" font-size="13" fill="#e7c9a5">  "created_at"</text>
  <text x="200" y="396" font-size="13" fill="#a8a39b">:</text>
  <text x="220" y="396" font-size="13" fill="#7c9">"2026-12-16T10:29:01Z"</text>
  <text x="66" y="416" font-size="13" fill="#a8a39b">}</text>
  <text x="66" y="454" font-size="13" fill="#7c9">$</text>
  <text x="82" y="454" font-size="13" fill="#e8e4dc">curl http://localhost:8000/api/bookings/1042</text>
  <text x="66" y="486" font-size="12" fill="#a8a39b">HTTP/1.1</text>
  <rect x="150" y="474" width="50" height="20" rx="4" fill="#2f7d52"/>
  <text x="175" y="488" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">200</text>
  <text x="210" y="488" font-size="13" fill="#e8e4dc">OK</text>
  <text x="66" y="524" font-size="13" fill="#a8a39b">{</text>
  <text x="82" y="544" font-size="13" fill="#e7c9a5">  "id"</text>
  <text x="140" y="544" font-size="13" fill="#a8a39b">:</text>
  <text x="160" y="544" font-size="13" fill="#7c9">1042</text>
  <text x="200" y="544" font-size="13" fill="#a8a39b">,</text>
  <text x="82" y="566" font-size="13" fill="#e7c9a5">  "name"</text>
  <text x="150" y="566" font-size="13" fill="#a8a39b">:</text>
  <text x="170" y="566" font-size="13" fill="#7c9">"Ravi"</text>
  <text x="220" y="566" font-size="13" fill="#a8a39b">,</text>
  <text x="82" y="588" font-size="13" fill="#e7c9a5">  "status"</text>
  <text x="170" y="588" font-size="13" fill="#a8a39b">:</text>
  <text x="190" y="588" font-size="13" fill="#7c9">"new"</text>
  <text x="240" y="588" font-size="13" fill="#a8a39b">,</text>
  <text x="66" y="608" font-size="13" fill="#a8a39b">}</text>
  <text x="66" y="644" font-size="13" fill="#7c9">$</text>
  <text x="82" y="644" font-size="13" fill="#e8e4dc">â–ˆ</text>
  <text x="400" y="762" text-anchor="middle" font-size="10" fill="#8a857d" letter-spacing="2" font-family="-apple-system,'Segoe UI',Roboto,sans-serif">PROJECTNEST Â· BACKEND</text>
</svg>'''

FILES['project-6.svg'] = r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" font-family="-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif">
  <defs><linearGradient id="bg6" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fbf8f4"/><stop offset="1" stop-color="#f3e6d7"/>
  </linearGradient></defs>
  <rect width="800" height="800" fill="url(#bg6)"/>
  <rect x="60" y="60" width="680" height="680" rx="14" fill="#fff" stroke="#e7e1d8"/>
  <rect x="60" y="60" width="680" height="36" rx="14" fill="#f0ebe3"/>
  <rect x="60" y="80" width="680" height="16" fill="#f0ebe3"/>
  <circle cx="86" cy="78" r="5" fill="#e77"/><circle cx="106" cy="78" r="5" fill="#ec9"/><circle cx="126" cy="78" r="5" fill="#7c9"/>
  <rect x="160" y="70" width="380" height="16" rx="8" fill="#fff" stroke="#e0d8cc"/>
  <text x="170" y="82" font-size="11" fill="#6d6a65">localhost:5500/booking.html</text>
  <text x="100" y="150" font-size="24" font-weight="700" fill="#17171a">Book an appointment</text>
  <text x="100" y="172" font-size="12" fill="#6d6a65">Choose a service and a time that works for you</text>
  <text x="100" y="220" font-size="12" font-weight="600" fill="#8f5a26" letter-spacing="1">SERVICE</text>
  <rect x="100" y="236" width="120" height="42" rx="21" fill="#b5763a"/>
  <text x="160" y="262" text-anchor="middle" font-size="13" font-weight="600" fill="#fff">Haircut</text>
  <rect x="232" y="236" width="120" height="42" rx="21" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="292" y="262" text-anchor="middle" font-size="13" fill="#3b3a38">Colour</text>
  <rect x="364" y="236" width="120" height="42" rx="21" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="424" y="262" text-anchor="middle" font-size="13" fill="#3b3a38">Spa</text>
  <rect x="496" y="236" width="120" height="42" rx="21" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="556" y="262" text-anchor="middle" font-size="13" fill="#3b3a38">More</text>
  <text x="100" y="320" font-size="12" font-weight="600" fill="#8f5a26" letter-spacing="1">TIME</text>
  <rect x="100" y="336" width="90" height="46" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="145" y="364" text-anchor="middle" font-size="13" fill="#3b3a38">9:00</text>
  <rect x="200" y="336" width="90" height="46" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="245" y="364" text-anchor="middle" font-size="13" fill="#3b3a38">10:00</text>
  <rect x="300" y="336" width="90" height="46" rx="10" fill="#b5763a"/>
  <text x="345" y="364" text-anchor="middle" font-size="13" font-weight="600" fill="#fff">11:00</text>
  <rect x="400" y="336" width="90" height="46" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="445" y="364" text-anchor="middle" font-size="13" fill="#3b3a38">12:00</text>
  <rect x="500" y="336" width="90" height="46" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="545" y="364" text-anchor="middle" font-size="13" fill="#3b3a38">13:00</text>
  <rect x="600" y="336" width="90" height="46" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="645" y="364" text-anchor="middle" font-size="13" fill="#3b3a38">14:00</text>
  <rect x="100" y="394" width="90" height="46" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="145" y="422" text-anchor="middle" font-size="13" fill="#3b3a38">15:00</text>
  <rect x="200" y="394" width="90" height="46" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="245" y="422" text-anchor="middle" font-size="13" fill="#3b3a38">16:00</text>
  <rect x="300" y="394" width="90" height="46" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="345" y="422" text-anchor="middle" font-size="13" fill="#3b3a38">17:00</text>
  <rect x="400" y="394" width="90" height="46" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="445" y="422" text-anchor="middle" font-size="13" fill="#3b3a38">18:00</text>
  <text x="100" y="480" font-size="12" font-weight="600" fill="#8f5a26" letter-spacing="1">YOUR NAME</text>
  <rect x="100" y="494" width="350" height="44" rx="8" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="116" y="522" font-size="13" fill="#6d6a65">Your name</text>
  <rect x="100" y="566" width="590" height="50" rx="25" fill="#b5763a"/>
  <text x="395" y="596" text-anchor="middle" font-size="14" font-weight="600" fill="#fff">Confirm booking</text>
  <text x="400" y="722" text-anchor="middle" font-size="10" fill="#8a857d" letter-spacing="2">PROJECTNEST Â· WEB APP</text>
</svg>'''

for name, content in FILES.items():
    (IMG / name).write_text(content, encoding='utf-8')
    print(f"  wrote static/img/{name}")

print(f"\nDone â€” {len(FILES)} SVGs created in {IMG}")