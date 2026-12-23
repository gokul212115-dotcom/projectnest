"""Creates 6 SVG mockup images for the ProjectNest service cards."""
from pathlib import Path

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
IMG = ROOT / 'static' / 'img'
IMG.mkdir(parents=True, exist_ok=True)

FILES = {}

# â”€â”€â”€â”€â”€â”€â”€â”€â”€ service-1 : Mini Project â”€â”€â”€â”€â”€â”€â”€â”€â”€
FILES['service-1.svg'] = r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" font-family="-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif">
  <defs><linearGradient id="s1bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fbf8f4"/><stop offset="1" stop-color="#f3e6d7"/>
  </linearGradient></defs>
  <rect width="800" height="800" fill="url(#s1bg)"/>
  <text x="70" y="110" font-size="12" font-weight="600" fill="#8f5a26" letter-spacing="3">SMALL SCOPE Â· FAST DELIVERY</text>
  <text x="70" y="166" font-size="46" font-weight="700" fill="#17171a">Mini Project</text>
  <rect x="70" y="206" width="240" height="6" rx="3" fill="#b5763a"/>

  <!-- small code window -->
  <rect x="70" y="262" width="460" height="270" rx="12" fill="#fff" stroke="#e7e1d8"/>
  <rect x="70" y="262" width="460" height="34" rx="12" fill="#f0ebe3"/>
  <rect x="70" y="282" width="460" height="14" fill="#f0ebe3"/>
  <circle cx="94" cy="280" r="5" fill="#e77"/><circle cx="114" cy="280" r="5" fill="#ec9"/><circle cx="134" cy="280" r="5" fill="#7c9"/>
  <text x="170" y="284" font-size="10" fill="#6d6a65">app.py</text>
  <text x="90" y="326" font-size="12" font-family="Menlo,Consolas,monospace" fill="#8f5a26">def</text>
  <text x="122" y="326" font-size="12" font-family="Menlo,Consolas,monospace" fill="#17171a">main():</text>
  <text x="106" y="352" font-size="12" font-family="Menlo,Consolas,monospace" fill="#3b3a38">data = load_records()</text>
  <text x="106" y="378" font-size="12" font-family="Menlo,Consolas,monospace" fill="#3b3a38">result = process(data)</text>
  <text x="106" y="404" font-size="12" font-family="Menlo,Consolas,monospace" fill="#3b3a38">return result</text>
  <text x="90" y="440" font-size="12" font-family="Menlo,Consolas,monospace" fill="#8f5a26">if</text>
  <text x="112" y="440" font-size="12" font-family="Menlo,Consolas,monospace" fill="#17171a">__name__ ==</text>
  <text x="220" y="440" font-size="12" font-family="Menlo,Consolas,monospace" fill="#7c9">"__main__"</text>
  <text x="292" y="440" font-size="12" font-family="Menlo,Consolas,monospace" fill="#17171a">:</text>
  <text x="106" y="466" font-size="12" font-family="Menlo,Consolas,monospace" fill="#3b3a38">main()</text>

  <!-- timeline -->
  <text x="570" y="290" font-size="11" font-weight="600" fill="#8f5a26" letter-spacing="2">TIMELINE</text>
  <line x1="570" y1="320" x2="570" y2="510" stroke="#d8d2c7" stroke-width="2"/>
  <circle cx="570" cy="320" r="7" fill="#b5763a"/>
  <text x="590" y="324" font-size="12" fill="#17171a" font-weight="600">Week 1</text>
  <text x="590" y="340" font-size="10" fill="#6d6a65">Plan &amp; scope</text>
  <circle cx="570" cy="390" r="7" fill="#b5763a"/>
  <text x="590" y="394" font-size="12" fill="#17171a" font-weight="600">Week 2</text>
  <text x="590" y="410" font-size="10" fill="#6d6a65">Build &amp; test</text>
  <circle cx="570" cy="460" r="7" fill="#b5763a"/>
  <text x="590" y="464" font-size="12" fill="#17171a" font-weight="600">Week 3</text>
  <text x="590" y="480" font-size="10" fill="#6d6a65">Deliver + guide</text>

  <!-- deliverable badges -->
  <rect x="70" y="570" width="140" height="42" rx="21" fill="#fff" stroke="#e7e1d8"/>
  <text x="140" y="596" text-anchor="middle" font-size="12" font-weight="600" fill="#3b3a38">Source code</text>
  <rect x="222" y="570" width="120" height="42" rx="21" fill="#fff" stroke="#e7e1d8"/>
  <text x="282" y="596" text-anchor="middle" font-size="12" font-weight="600" fill="#3b3a38">Setup guide</text>
  <rect x="354" y="570" width="110" height="42" rx="21" fill="#b5763a"/>
  <text x="409" y="596" text-anchor="middle" font-size="12" font-weight="600" fill="#fff">Short report</text>

  <text x="400" y="740" text-anchor="middle" font-size="11" fill="#8a857d" letter-spacing="3">PROJECTNEST Â· MINI PROJECT</text>
</svg>'''

# â”€â”€â”€â”€â”€â”€â”€â”€â”€ service-2 : Full Project â”€â”€â”€â”€â”€â”€â”€â”€â”€
FILES['service-2.svg'] = r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" font-family="-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif">
  <defs><linearGradient id="s2bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fbf8f4"/><stop offset="1" stop-color="#f3e6d7"/>
  </linearGradient></defs>
  <rect width="800" height="800" fill="url(#s2bg)"/>
  <text x="70" y="110" font-size="12" font-weight="600" fill="#8f5a26" letter-spacing="3">END TO END Â· FULL STACK</text>
  <text x="70" y="166" font-size="46" font-weight="700" fill="#17171a">Full Project</text>
  <rect x="70" y="206" width="240" height="6" rx="3" fill="#b5763a"/>

  <!-- frontend box -->
  <rect x="70" y="270" width="290" height="120" rx="12" fill="#fff" stroke="#e7e1d8"/>
  <rect x="70" y="270" width="290" height="30" rx="12" fill="#f3e6d7"/>
  <rect x="70" y="288" width="290" height="12" fill="#f3e6d7"/>
  <text x="90" y="290" font-size="11" font-weight="600" fill="#8f5a26" letter-spacing="1">FRONTEND</text>
  <text x="90" y="332" font-size="18" font-weight="700" fill="#17171a">UI / UX</text>
  <text x="90" y="356" font-size="12" fill="#6d6a65">Responsive Â· accessible Â· tested</text>
  <rect x="90" y="368" width="80" height="18" rx="9" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="130" y="381" text-anchor="middle" font-size="9" fill="#3b3a38">HTML Â· CSS</text>
  <rect x="178" y="368" width="80" height="18" rx="9" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="218" y="381" text-anchor="middle" font-size="9" fill="#3b3a38">React / Django</text>

  <!-- arrow -->
  <path d="M 215 396 L 215 420" stroke="#b5763a" stroke-width="2" fill="none"/>
  <path d="M 205 412 L 215 424 L 225 412" fill="#b5763a"/>

  <!-- backend box -->
  <rect x="70" y="430" width="290" height="120" rx="12" fill="#fff" stroke="#e7e1d8"/>
  <rect x="70" y="430" width="290" height="30" rx="12" fill="#f3e6d7"/>
  <rect x="70" y="448" width="290" height="12" fill="#f3e6d7"/>
  <text x="90" y="450" font-size="11" font-weight="600" fill="#8f5a26" letter-spacing="1">BACKEND</text>
  <text x="90" y="492" font-size="18" font-weight="700" fill="#17171a">APIs &amp; Logic</text>
  <text x="90" y="516" font-size="12" fill="#6d6a65">Auth Â· validation Â· business rules</text>
  <rect x="90" y="528" width="80" height="18" rx="9" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="130" y="541" text-anchor="middle" font-size="9" fill="#3b3a38">REST Â· JSON</text>
  <rect x="178" y="528" width="100" height="18" rx="9" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="228" y="541" text-anchor="middle" font-size="9" fill="#3b3a38">Django / Express</text>

  <!-- arrow -->
  <path d="M 215 556 L 215 580" stroke="#b5763a" stroke-width="2" fill="none"/>
  <path d="M 205 572 L 215 584 L 225 572" fill="#b5763a"/>

  <!-- database box -->
  <rect x="70" y="590" width="290" height="90" rx="12" fill="#fff" stroke="#e7e1d8"/>
  <rect x="70" y="590" width="290" height="30" rx="12" fill="#f3e6d7"/>
  <rect x="70" y="608" width="290" height="12" fill="#f3e6d7"/>
  <text x="90" y="610" font-size="11" font-weight="600" fill="#8f5a26" letter-spacing="1">DATABASE</text>
  <text x="90" y="650" font-size="16" font-weight="700" fill="#17171a">MySQL / PostgreSQL / SQLite</text>
  <text x="90" y="670" font-size="11" fill="#6d6a65">Schema Â· migrations Â· backups</text>

  <!-- deliverables checklist -->
  <rect x="400" y="270" width="330" height="410" rx="12" fill="#fff" stroke="#e7e1d8"/>
  <text x="430" y="306" font-size="11" font-weight="600" fill="#8f5a26" letter-spacing="2">DELIVERABLES</text>
  <line x1="430" y1="322" x2="700" y2="322" stroke="#f0ebe3"/>
  <g font-size="13" fill="#3b3a38">
    <circle cx="446" cy="352" r="10" fill="#eef7f1"/>
    <text x="442" y="357" font-size="12" fill="#2f7d52" font-weight="700">âœ“</text>
    <text x="466" y="357">Complete source code</text>

    <circle cx="446" cy="396" r="10" fill="#eef7f1"/>
    <text x="442" y="401" font-size="12" fill="#2f7d52" font-weight="700">âœ“</text>
    <text x="466" y="401">Full project report</text>

    <circle cx="446" cy="440" r="10" fill="#eef7f1"/>
    <text x="442" y="445" font-size="12" fill="#2f7d52" font-weight="700">âœ“</text>
    <text x="466" y="445">Presentation slides</text>

    <circle cx="446" cy="484" r="10" fill="#eef7f1"/>
    <text x="442" y="489" font-size="12" fill="#2f7d52" font-weight="700">âœ“</text>
    <text x="466" y="489">ER diagrams &amp; flowcharts</text>

    <circle cx="446" cy="528" r="10" fill="#eef7f1"/>
    <text x="442" y="533" font-size="12" fill="#2f7d52" font-weight="700">âœ“</text>
    <text x="466" y="533">Setup guide &amp; README</text>

    <circle cx="446" cy="572" r="10" fill="#eef7f1"/>
    <text x="442" y="577" font-size="12" fill="#2f7d52" font-weight="700">âœ“</text>
    <text x="466" y="577">Viva / demo support</text>

    <circle cx="446" cy="616" r="10" fill="#eef7f1"/>
    <text x="442" y="621" font-size="12" fill="#2f7d52" font-weight="700">âœ“</text>
    <text x="466" y="621">Free revisions (7 days)</text>
  </g>

  <text x="400" y="740" text-anchor="middle" font-size="11" fill="#8a857d" letter-spacing="3">PROJECTNEST Â· FULL PROJECT</text>
</svg>'''

# â”€â”€â”€â”€â”€â”€â”€â”€â”€ service-3 : Web Application â”€â”€â”€â”€â”€â”€â”€â”€â”€
FILES['service-3.svg'] = r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" font-family="-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif">
  <defs><linearGradient id="s3bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fbf8f4"/><stop offset="1" stop-color="#f3e6d7"/>
  </linearGradient></defs>
  <rect width="800" height="800" fill="url(#s3bg)"/>
  <text x="70" y="110" font-size="12" font-weight="600" fill="#8f5a26" letter-spacing="3">BROWSER Â· RESPONSIVE Â· FAST</text>
  <text x="70" y="166" font-size="46" font-weight="700" fill="#17171a">Web Application</text>
  <rect x="70" y="206" width="240" height="6" rx="3" fill="#b5763a"/>

  <!-- browser window -->
  <rect x="70" y="260" width="660" height="420" rx="14" fill="#fff" stroke="#e7e1d8"/>
  <rect x="70" y="260" width="660" height="36" rx="14" fill="#f0ebe3"/>
  <rect x="70" y="280" width="660" height="16" fill="#f0ebe3"/>
  <circle cx="96" cy="278" r="5" fill="#e77"/><circle cx="116" cy="278" r="5" fill="#ec9"/><circle cx="136" cy="278" r="5" fill="#7c9"/>
  <rect x="176" y="270" width="360" height="16" rx="8" fill="#fff" stroke="#e0d8cc"/>
  <text x="186" y="282" font-size="10" fill="#6d6a65">app.example.com/dashboard</text>

  <!-- sidebar -->
  <rect x="70" y="296" width="120" height="384" fill="#1c1c20"/>
  <text x="88" y="326" font-size="13" font-weight="700" fill="#fff">App</text>
  <rect x="84" y="340" width="92" height="26" rx="6" fill="#b5763a"/>
  <text x="96" y="357" font-size="10" font-weight="600" fill="#fff">Dashboard</text>
  <text x="96" y="386" font-size="10" fill="#a8a39b">Projects</text>
  <text x="96" y="410" font-size="10" fill="#a8a39b">Users</text>
  <text x="96" y="434" font-size="10" fill="#a8a39b">Reports</text>
  <text x="96" y="458" font-size="10" fill="#a8a39b">Settings</text>

  <!-- main content cards 2x2 -->
  <text x="210" y="330" font-size="14" font-weight="700" fill="#17171a">Overview</text>

  <rect x="210" y="346" width="160" height="100" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="226" y="370" font-size="9" fill="#6d6a65" letter-spacing="1">ACTIVE USERS</text>
  <text x="226" y="402" font-size="22" font-weight="700" fill="#17171a">248</text>
  <text x="226" y="424" font-size="9" fill="#2f7d52">+ 12% vs last week</text>

  <rect x="384" y="346" width="160" height="100" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="400" y="370" font-size="9" fill="#6d6a65" letter-spacing="1">REVENUE</text>
  <text x="400" y="402" font-size="22" font-weight="700" fill="#17171a">â‚¹42.8k</text>
  <text x="400" y="424" font-size="9" fill="#2f7d52">+ 5% vs last month</text>

  <rect x="558" y="346" width="160" height="100" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="574" y="370" font-size="9" fill="#6d6a65" letter-spacing="1">ORDERS</text>
  <text x="574" y="402" font-size="22" font-weight="700" fill="#17171a">1,024</text>
  <text x="574" y="424" font-size="9" fill="#a97518">12 pending</text>

  <!-- bar chart -->
  <rect x="210" y="466" width="334" height="200" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="226" y="490" font-size="11" font-weight="600" fill="#3b3a38">Weekly activity</text>
  <line x1="226" y1="640" x2="528" y2="640" stroke="#e7e1d8"/>
  <rect x="240" y="560" width="22" height="80" fill="#f3e6d7"/>
  <rect x="272" y="530" width="22" height="110" fill="#b5763a"/>
  <rect x="304" y="580" width="22" height="60" fill="#f3e6d7"/>
  <rect x="336" y="510" width="22" height="130" fill="#b5763a"/>
  <rect x="368" y="540" width="22" height="100" fill="#f3e6d7"/>
  <rect x="400" y="490" width="22" height="150" fill="#b5763a"/>
  <rect x="432" y="550" width="22" height="90" fill="#f3e6d7"/>
  <rect x="464" y="520" width="22" height="120" fill="#b5763a"/>
  <text x="251" y="660" text-anchor="middle" font-size="9" fill="#6d6a65">M</text>
  <text x="283" y="660" text-anchor="middle" font-size="9" fill="#6d6a65">T</text>
  <text x="315" y="660" text-anchor="middle" font-size="9" fill="#6d6a65">W</text>
  <text x="347" y="660" text-anchor="middle" font-size="9" fill="#6d6a65">T</text>
  <text x="379" y="660" text-anchor="middle" font-size="9" fill="#6d6a65">F</text>
  <text x="411" y="660" text-anchor="middle" font-size="9" fill="#6d6a65">S</text>
  <text x="443" y="660" text-anchor="middle" font-size="9" fill="#6d6a65">S</text>
  <text x="475" y="660" text-anchor="middle" font-size="9" fill="#6d6a65">M</text>

  <!-- side list -->
  <rect x="558" y="466" width="160" height="200" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="574" y="490" font-size="11" font-weight="600" fill="#3b3a38">Recent</text>
  <circle cx="582" cy="516" r="10" fill="#b5763a"/>
  <text x="600" y="520" font-size="10" fill="#3b3a38">New order</text>
  <circle cx="582" cy="552" r="10" fill="#8f5a26"/>
  <text x="600" y="556" font-size="10" fill="#3b3a38">Payment</text>
  <circle cx="582" cy="588" r="10" fill="#6d6a65"/>
  <text x="600" y="592" font-size="10" fill="#3b3a38">Sign up</text>
  <circle cx="582" cy="624" r="10" fill="#2f7d52"/>
  <text x="600" y="628" font-size="10" fill="#3b3a38">Completed</text>

  <text x="400" y="740" text-anchor="middle" font-size="11" fill="#8a857d" letter-spacing="3">PROJECTNEST Â· WEB APP</text>
</svg>'''

# â”€â”€â”€â”€â”€â”€â”€â”€â”€ service-4 : Mobile App â”€â”€â”€â”€â”€â”€â”€â”€â”€
FILES['service-4.svg'] = r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" font-family="-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif">
  <defs><linearGradient id="s4bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fbf8f4"/><stop offset="1" stop-color="#f3e6d7"/>
  </linearGradient></defs>
  <rect width="800" height="800" fill="url(#s4bg)"/>
  <text x="70" y="110" font-size="12" font-weight="600" fill="#8f5a26" letter-spacing="3">IOS Â· ANDROID Â· CROSS-PLATFORM</text>
  <text x="70" y="166" font-size="46" font-weight="700" fill="#17171a">Mobile App</text>
  <rect x="70" y="206" width="240" height="6" rx="3" fill="#b5763a"/>

  <!-- phone 1 : welcome -->
  <rect x="70" y="270" width="200" height="410" rx="26" fill="#fff" stroke="#3b3a38" stroke-width="5"/>
  <rect x="128" y="282" width="84" height="14" rx="7" fill="#121214"/>
  <text x="90" y="316" font-size="9" fill="#6d6a65">9:41</text>
  <circle cx="170" cy="400" r="46" fill="#f3e6d7"/>
  <circle cx="170" cy="400" r="28" fill="#b5763a"/>
  <text x="170" y="406" text-anchor="middle" font-size="20" font-weight="700" fill="#fff">P</text>
  <text x="170" y="482" text-anchor="middle" font-size="15" font-weight="700" fill="#17171a">Welcome</text>
  <text x="170" y="502" text-anchor="middle" font-size="10" fill="#6d6a65">Start your journey</text>
  <rect x="102" y="580" width="136" height="36" rx="18" fill="#b5763a"/>
  <text x="170" y="603" text-anchor="middle" font-size="11" font-weight="600" fill="#fff">Get started</text>
  <text x="170" y="638" text-anchor="middle" font-size="10" fill="#6d6a65">Already have an account?</text>

  <!-- phone 2 : list -->
  <rect x="300" y="250" width="200" height="440" rx="26" fill="#fff" stroke="#3b3a38" stroke-width="5"/>
  <rect x="358" y="262" width="84" height="14" rx="7" fill="#121214"/>
  <text x="320" y="296" font-size="9" fill="#6d6a65">9:41</text>
  <text x="320" y="340" font-size="16" font-weight="700" fill="#17171a">Projects</text>
  <rect x="320" y="352" width="160" height="28" rx="14" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="336" y="371" font-size="10" fill="#6d6a65">Searchâ€¦</text>

  <rect x="320" y="398" width="160" height="52" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <circle cx="342" cy="424" r="14" fill="#b5763a"/>
  <text x="342" y="429" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">1</text>
  <text x="364" y="420" font-size="11" font-weight="600" fill="#17171a">Dashboard</text>
  <text x="364" y="436" font-size="9" fill="#6d6a65">In progress Â· 80%</text>

  <rect x="320" y="458" width="160" height="52" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <circle cx="342" cy="484" r="14" fill="#8f5a26"/>
  <text x="342" y="489" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">2</text>
  <text x="364" y="480" font-size="11" font-weight="600" fill="#17171a">Auth flow</text>
  <text x="364" y="496" font-size="9" fill="#6d6a65">Completed</text>

  <rect x="320" y="518" width="160" height="52" rx="10" fill="#fbf8f4" stroke="#e7e1d8"/>
  <circle cx="342" cy="544" r="14" fill="#6d6a65"/>
  <text x="342" y="549" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">3</text>
  <text x="364" y="540" font-size="11" font-weight="600" fill="#17171a">Settings</text>
  <text x="364" y="556" font-size="9" fill="#6d6a65">Not started</text>

  <!-- phone 3 : detail -->
  <rect x="530" y="270" width="200" height="410" rx="26" fill="#fff" stroke="#3b3a38" stroke-width="5"/>
  <rect x="588" y="282" width="84" height="14" rx="7" fill="#121214"/>
  <text x="550" y="316" font-size="9" fill="#6d6a65">9:41</text>
  <circle cx="630" cy="382" r="42" fill="#f3e6d7"/>
  <circle cx="630" cy="382" r="28" fill="#8f5a26"/>
  <text x="630" y="388" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">RK</text>
  <text x="630" y="452" text-anchor="middle" font-size="14" font-weight="700" fill="#17171a">Ravi Kumar</text>
  <text x="630" y="470" text-anchor="middle" font-size="10" fill="#6d6a65">Project Manager</text>
  <rect x="562" y="492" width="136" height="34" rx="8" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="572" y="513" font-size="10" fill="#6d6a65">Email</text>
  <text x="688" y="513" text-anchor="end" font-size="10" fill="#17171a">ravi@ex.com</text>
  <rect x="562" y="536" width="136" height="34" rx="8" fill="#fbf8f4" stroke="#e7e1d8"/>
  <text x="572" y="557" font-size="10" fill="#6d6a65">Status</text>
  <rect x="636" y="544" width="54" height="18" rx="9" fill="#eef7f1"/>
  <text x="663" y="557" text-anchor="middle" font-size="9" fill="#2f7d52" font-weight="600">ACTIVE</text>
  <rect x="562" y="580" width="136" height="34" rx="8" fill="#b5763a"/>
  <text x="630" y="602" text-anchor="middle" font-size="11" font-weight="600" fill="#fff">Message</text>

  <text x="400" y="740" text-anchor="middle" font-size="11" fill="#8a857d" letter-spacing="3">PROJECTNEST Â· MOBILE APP</text>
</svg>'''

# â”€â”€â”€â”€â”€â”€â”€â”€â”€ service-5 : Database & Backend â”€â”€â”€â”€â”€â”€â”€â”€â”€
FILES['service-5.svg'] = r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" font-family="-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif">
  <defs><linearGradient id="s5bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#1c1c20"/><stop offset="1" stop-color="#121214"/>
  </linearGradient></defs>
  <rect width="800" height="800" fill="url(#s5bg)"/>
  <text x="70" y="110" font-size="12" font-weight="600" fill="#e7c9a5" letter-spacing="3">SCHEMA Â· API Â· INFRASTRUCTURE</text>
  <text x="70" y="166" font-size="46" font-weight="700" fill="#fff">Database &amp; Backend</text>
  <rect x="70" y="206" width="240" height="6" rx="3" fill="#b5763a"/>

  <!-- server rack -->
  <rect x="70" y="270" width="260" height="360" rx="12" fill="#2a2a30" stroke="#3b3a38"/>
  <text x="86" y="296" font-size="10" font-weight="600" fill="#a8a39b" letter-spacing="2">SERVER</text>
  <!-- server units -->
  <rect x="86" y="316" width="228" height="80" rx="6" fill="#1c1c20" stroke="#3b3a38"/>
  <circle cx="102" cy="356" r="4" fill="#7c9"/>
  <circle cx="116" cy="356" r="4" fill="#7c9"/>
  <circle cx="130" cy="356" r="4" fill="#a97518"/>
  <text x="150" y="350" font-size="10" fill="#e8e4dc">web-01</text>
  <text x="150" y="366" font-size="9" fill="#8a857d">:8000 Â· gunicorn</text>
  <text x="296" y="360" text-anchor="end" font-size="10" fill="#7c9" font-family="Menlo,Consolas,monospace">RUN</text>

  <rect x="86" y="406" width="228" height="80" rx="6" fill="#1c1c20" stroke="#3b3a38"/>
  <circle cx="102" cy="446" r="4" fill="#7c9"/>
  <circle cx="116" cy="446" r="4" fill="#7c9"/>
  <circle cx="130" cy="446" r="4" fill="#7c9"/>
  <text x="150" y="440" font-size="10" fill="#e8e4dc">web-02</text>
  <text x="150" y="456" font-size="9" fill="#8a857d">:8001 Â· gunicorn</text>
  <text x="296" y="450" text-anchor="end" font-size="10" fill="#7c9" font-family="Menlo,Consolas,monospace">RUN</text>

  <rect x="86" y="496" width="228" height="80" rx="6" fill="#1c1c20" stroke="#3b3a38"/>
  <circle cx="102" cy="536" r="4" fill="#a97518"/>
  <circle cx="116" cy="536" r="4" fill="#7c9"/>
  <circle cx="130" cy="536" r="4" fill="#7c9"/>
  <text x="150" y="530" font-size="10" fill="#e8e4dc">worker-01</text>
  <text x="150" y="546" font-size="9" fill="#8a857d">celery Â· background</text>
  <text x="296" y="540" text-anchor="end" font-size="10" fill="#a97518" font-family="Menlo,Consolas,monospace">BUSY</text>

  <!-- database cylinder -->
  <rect x="400" y="270" width="330" height="120" rx="12" fill="#2a2a30" stroke="#3b3a38"/>
  <text x="416" y="296" font-size="10" font-weight="600" fill="#a8a39b" letter-spacing="2">DATABASE</text>
  <ellipse cx="565" cy="360" rx="120" ry="20" fill="#1c1c20" stroke="#3b3a38"/>
  <rect x="445" y="340" width="240" height="40" fill="#1c1c20" stroke="#3b3a38" stroke-width="0"/>
  <ellipse cx="565" cy="340" rx="120" ry="20" fill="#1c1c20" stroke="#3b3a38"/>
  <text x="565" y="345" text-anchor="middle" font-size="13" font-weight="700" fill="#e7c9a5" font-family="Menlo,Consolas,monospace">bookings</text>
  <text x="565" y="380" text-anchor="middle" font-size="10" fill="#8a857d">postgresql Â· 128 MB</text>

  <!-- API endpoints -->
  <rect x="400" y="410" width="330" height="220" rx="12" fill="#2a2a30" stroke="#3b3a38"/>
  <text x="416" y="436" font-size="10" font-weight="600" fill="#a8a39b" letter-spacing="2">API ENDPOINTS</text>
  <line x1="416" y1="452" x2="714" y2="452" stroke="#3b3a38"/>

  <rect x="416" y="466" width="42" height="20" rx="4" fill="#2f7d52"/>
  <text x="437" y="480" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">GET</text>
  <text x="470" y="480" font-size="11" fill="#e8e4dc" font-family="Menlo,Consolas,monospace">/api/bookings</text>

  <rect x="416" y="498" width="42" height="20" rx="4" fill="#b5763a"/>
  <text x="437" y="512" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">POST</text>
  <text x="470" y="512" font-size="11" fill="#e8e4dc" font-family="Menlo,Consolas,monospace">/api/bookings</text>

  <rect x="416" y="530" width="42" height="20" rx="4" fill="#8f5a26"/>
  <text x="437" y="544" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">PUT</text>
  <text x="470" y="544" font-size="11" fill="#e8e4dc" font-family="Menlo,Consolas,monospace">/api/bookings/1042</text>

  <rect x="416" y="562" width="42" height="20" rx="4" fill="#b3392f"/>
  <text x="437" y="576" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">DEL</text>
  <text x="470" y="576" font-size="11" fill="#e8e4dc" font-family="Menlo,Consolas,monospace">/api/bookings/1042</text>

  <rect x="416" y="594" width="42" height="20" rx="4" fill="#2f7d52"/>
  <text x="437" y="608" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">GET</text>
  <text x="470" y="608" font-size="11" fill="#e8e4dc" font-family="Menlo,Consolas,monospace">/api/health</text>

  <text x="400" y="740" text-anchor="middle" font-size="11" fill="#8a857d" letter-spacing="3">PROJECTNEST Â· BACKEND</text>
</svg>'''

# â”€â”€â”€â”€â”€â”€â”€â”€â”€ service-6 : Documentation & Report â”€â”€â”€â”€â”€â”€â”€â”€â”€
FILES['service-6.svg'] = r'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" font-family="-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif">
  <defs><linearGradient id="s6bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fbf8f4"/><stop offset="1" stop-color="#f3e6d7"/>
  </linearGradient></defs>
  <rect width="800" height="800" fill="url(#s6bg)"/>
  <text x="70" y="110" font-size="12" font-weight="600" fill="#8f5a26" letter-spacing="3">REPORT Â· SYNOPSIS Â· SLIDES</text>
  <text x="70" y="166" font-size="46" font-weight="700" fill="#17171a">Documentation</text>
  <rect x="70" y="206" width="240" height="6" rx="3" fill="#b5763a"/>

  <!-- stacked pages (back to front) -->
  <rect x="150" y="280" width="380" height="440" rx="8" fill="#f3e6d7" stroke="#e7e1d8"/>
  <rect x="120" y="260" width="380" height="440" rx="8" fill="#fbf8f4" stroke="#e7e1d8"/>
  <rect x="90" y="240" width="380" height="440" rx="8" fill="#fff" stroke="#c9c2b6"/>

  <!-- front page content -->
  <rect x="118" y="268" width="324" height="42" rx="4" fill="#b5763a"/>
  <text x="280" y="295" text-anchor="middle" font-size="14" font-weight="700" fill="#fff" letter-spacing="2">PROJECT REPORT</text>

  <text x="118" y="346" font-size="18" font-weight="700" fill="#17171a">Inventory Dashboard</text>
  <text x="118" y="368" font-size="11" fill="#6d6a65">Django Â· SQLite Â· HTML / CSS</text>
  <line x1="118" y1="390" x2="442" y2="390" stroke="#e7e1d8"/>

  <text x="118" y="420" font-size="11" font-weight="600" fill="#8f5a26" letter-spacing="2">CONTENTS</text>
  <g font-size="11" fill="#3b3a38">
    <text x="118" y="446">1. Introduction</text>
    <text x="118" y="464">2. System Analysis</text>
    <text x="118" y="482">3. Database Design</text>
    <text x="118" y="500">4. Implementation</text>
    <text x="118" y="518">5. Testing &amp; Results</text>
    <text x="118" y="536">6. Conclusion</text>
    <text x="118" y="554">7. References</text>
  </g>

  <text x="118" y="600" font-size="10" fill="#6d6a65">24 pages Â· 6 chapters Â· 12 diagrams</text>

  <!-- PDF badge -->
  <rect x="470" y="430" width="180" height="90" rx="12" fill="#1c1c20"/>
  <rect x="490" y="452" width="44" height="46" rx="4" fill="#b3392f"/>
  <text x="512" y="482" text-anchor="middle" font-size="14" font-weight="700" fill="#fff" font-family="Menlo,Consolas,monospace">PDF</text>
  <text x="548" y="472" font-size="13" font-weight="700" fill="#fff">project_report</text>
  <text x="548" y="492" font-size="10" fill="#a8a39b">2.4 MB Â· 24 pages</text>

  <!-- deliverable pills -->
  <rect x="70" y="690" width="130" height="34" rx="17" fill="#fff" stroke="#e7e1d8"/>
  <text x="135" y="712" text-anchor="middle" font-size="11" font-weight="600" fill="#3b3a38">Synopsis</text>
  <rect x="210" y="690" width="110" height="34" rx="17" fill="#fff" stroke="#e7e1d8"/>
  <text x="265" y="712" text-anchor="middle" font-size="11" font-weight="600" fill="#3b3a38">Manual</text>
  <rect x="330" y="690" width="130" height="34" rx="17" fill="#fff" stroke="#e7e1d8"/>
  <text x="395" y="712" text-anchor="middle" font-size="11" font-weight="600" fill="#3b3a38">Diagrams</text>
  <rect x="470" y="690" width="130" height="34" rx="17" fill="#b5763a"/>
  <text x="535" y="712" text-anchor="middle" font-size="11" font-weight="600" fill="#fff">Slides (PPT)</text>

  <text x="400" y="760" text-anchor="middle" font-size="11" fill="#8a857d" letter-spacing="3">PROJECTNEST Â· DOCUMENTATION</text>
</svg>'''

for name, content in FILES.items():
    (IMG / name).write_text(content, encoding='utf-8')
    print(f"  wrote static/img/{name}")

print(f"\nDone â€” {len(FILES)} service SVGs created in {IMG}")