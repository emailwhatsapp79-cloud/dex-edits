"""MV29 - S4E10 mask trap (genius). Jane has no proof, so he 'blackmails' the killer for half the stolen money and hands him a
mask from a Mexican party store - the killer gives himself away and the cops are waiting. Cold open on 'This isn't mine?'.
Every piece <10 s (copyright). TikTok = full; YouTube drops the money hand-over and trims the mask look (<=59 s)."""
import sys, movie5
V = '/home/dex/Downloads/Movies edit/The mentalist/Season 4/The Mentalist-S4E10-720P.mp4'
CAPS = [(2248.3, 2249.0, 'WAIT.'), (2249.6, 2250.6, "THIS ISN'T *MINE?*"),
        (2167.2, 2168.5, "THAT'S A *SCARY* STORY."), (2169.1, 2171.2, 'BUT WITHOUT *PROOF,* IT\'S JUST A STORY.'),
        (2172.2, 2173.3, 'OH, ALMOST FORGOT.'), (2173.3, 2175.0, 'THE OTHER THING I FOUND IN THE *ASHES.*'),
        (2179.0, 2181.0, 'I SEARCHED YOUR HOUSE BEFORE YOU DID.'), (2181.3, 2183.8, "I TRIED TO CRACK YOUR *SAFE.* NOT MY SPECIALTY."),
        (2185.6, 2187.4, "DON'T WORRY. I'M NOT HERE TO *BUST* YOU."),
        (2189.7, 2191.0, 'I WANT *HALF* THE MONEY.'), (2192.4, 2193.1, 'HALF THE MONEY?'), (2193.7, 2195.3, "I THINK THAT'S VERY *GENEROUS.*"),
        (2196.2, 2198.8, 'I COULD ASK FOR MORE. *WHAT CHOICE DO YOU HAVE?*'),
        (2218.0, 2224.8, '~the killer pays up'), (2225.3, 2226.0, '*HALF.*'),
        (2232.0, 2233.0, 'NOW THE *MASK.*'), (2233.6, 2235.0, 'UH, YEAH, THE MASK, OF COURSE.'),
        (2242.0, 2248.0, '~he checks the mask...'),
        (2248.3, 2249.0, 'WAIT.'), (2249.6, 2250.6, "THIS ISN'T *MINE?*"),
        (2250.7, 2253.2, 'NO, I FOUND THAT AT A *MEXICAN PARTY STORE.*'), (2253.2, 2254.8, "THE COLORS ARE A GOOD MATCH, THOUGH."),
        (2255.6, 2257.7, '*HANDS IN THE AIR!*'), (2258.5, 2264.4, '~he just admitted it was his')]
TT = [(2248.0, 2250.7), (2167.0, 2175.2), (2178.8, 2188.7), (2189.5, 2199.0), (2218.0, 2226.4), (2231.8, 2237.0),
      (2242.0, 2248.0), (2248.0, 2255.2), (2255.4, 2264.6)]
YT = [p for p in TT if p != (2218.0, 2226.4)]; YT[5] = (2244.0, 2248.0)
yt = 'yt' in sys.argv
CFG = dict(name='mv29', src=V, parts=YT if yt else TT, caps=CAPS)
if __name__ == '__main__': movie5.render(CFG, f'/dev/shm/mask/out/mv29_{"yt" if yt else "tt"}.mp4')
