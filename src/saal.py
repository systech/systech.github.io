"""Pilt "valgus, millega saab rääkida": väike paneelile (üks sõna), suur loo lehele (terve lause)."""
X=(90,195,300,405,510)
LAUSED=[('hele','Hommikul hele ja jahe.','Bright and cool in the morning.'),('soe','Õhtul soojem ja hämaram.','Warmer and dimmer in the evening.'),
        ('kesk','Jäta ainult keskmine.','Leave just the middle one.'),('nupp','Pane see teisele nupule.','Put that on button two.')]
def saal(suur,sona=''):
    k=''.join(f'<path class="koonus k{i+1}" d="M{x-12} 48H{x+12}L{x+64} 332H{x-64}Z"/><ellipse class="laik k{i+1}" cx="{x}" cy="333" rx="64" ry="9"/>' for i,x in enumerate(X))
    l=''.join(f'<path d="M{x-17} 26h34v16a4 4 0 0 1-4 4h-26a4 4 0 0 1-4-4z" fill="var(--teras)"/><path class="klaas k{i+1}" d="M{x-12} 46h24v5h-24z"/>' for i,x in enumerate(X))
    mull=(f'<g class="mull"><path d="M172 118h330a12 12 0 0 1 12 12v44a12 12 0 0 1-12 12H214l-46 30 14-30h-10a12 12 0 0 1-12-12v-44a12 12 0 0 1 12-12z" fill="#fff"/><text x="337" y="161" font-size="25">{sona}</text></g>' if suur else
          f'<g class="mull"><path d="M168 92h322a14 14 0 0 1 14 14v72a14 14 0 0 1-14 14H214l-52 34 16-34h-10a14 14 0 0 1-14-14v-72a14 14 0 0 1 14-14z" fill="#fff"/><text x="329" y="159" font-size="48">{sona}</text></g>')
    nupud=('<g><path d="M462 226h100v44H462z" fill="var(--plaat)"/><circle cx="484" cy="248" r="10" fill="#fff"/><circle class="nupp2" cx="512" cy="248" r="10" fill="#fff"/><circle cx="540" cy="248" r="10" fill="#fff"/></g>' if suur else '')
    return (f'<svg class="saal {"suur" if suur else "vaike"}" data-v="hele" viewBox="0 0 600 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
      f'<path class="sein" d="M0 0h600v333H0z"/><path class="porand" d="M0 333h600v67H0z"/>{k}'
      f'<g stroke="var(--tint)" stroke-width="{2 if suur else 3.5}" stroke-linejoin="round"><path d="M0 333H600" fill="none"/><path d="M-4 -4h608v30H-4z" fill="var(--tint)"/>{l}{nupud}'
      f'<path d="M92 372V292a30 30 0 0 1 60 0V372z" fill="var(--kollane)"/><circle cx="122" cy="238" r="21" fill="#f4f5f3"/>{mull}</g></svg>')
