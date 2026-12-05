#!/usr/bin/env python3
"""Check the short texts of a document or a deck, slot by slot, for the shapes that mark a text as written by a model.

style_check.py reads prose paragraphs. This module reads the slots it skips: slide titles, the labels above them, card
and item titles, document headings, bullets, leads and speaker notes. The generators of sf-docs call it on every
render, so the model cannot skip it; a finding at level `error` stops the render, a finding at level `fix` is printed
with its rewrite move.

A slot is a dict:
  kind    'title' (a content slide or a document title), 'opener' (cover, section, agenda or closing slide title),
          'question' (a poll slide: a question is its job), 'label' (the small topic above a title), 'item' (a card,
          column, phase or box title), 'heading' (a heading of a document or an offer), 'bullet', 'lead', 'note',
          'para'
  text    the text as written (Markdown emphasis is ignored)
  where   where it is, for the report ("slide 4", "section 2.1")
  opener  for a label: True when its slide opens a section (cover, section, agenda, closing)
  context for a title: the text of its slide (lead, items, bullets), to check that the title carries a fact of it

Usage from a generator:
  findings = check_slots(slots, lang='it', refs=[text of the writing guidance])
  findings += check_titles(slots, lang='it')        # the shape of all the titles together
  errors = [f for f in findings if f['level'] == 'error']

Run directly on a Markdown file to list the findings of its headings (`#`, `##`, `###`):
  python3 slot_check.py <file.md> [--lang it|en] [--json]
"""
import json
import re
import sys

HEADS = ('title', 'opener', 'label', 'item', 'heading')
TEXTS = ('bullet', 'lead', 'note', 'para')
NUMBER_WORDS = {
    'it': {'due', 'tre', 'quattro', 'cinque', 'sei', 'sette', 'otto', 'nove', 'dieci', 'un', 'uno', 'una', 'zero'},
    'en': {'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'one', 'zero'},
}
STOP = {
    'it': set('il lo la i gli le un uno una di a da in con su per tra fra e o ma che non si del della dei delle al alla '
              'ai alle dal dalla nel nella nei nelle sul sulla come più anche sono è ogni tutto tutti questo questa'.split()),
    'en': set('the a an of to in on for with and or but that not is are be by as at from this these each all every '
              'more its it your our their'.split()),
}
ABBREV_END = re.compile(r'(?:\b(?:ecc|etc|S\.p\.A|S\.r\.l|Inc|Ltd|vs|ca|cfr|p\.es|e\.g|i\.e)\.|\.\.\.|…)$', re.I)
# A slot that is only a placeholder of a format example (`<what the title says>`, `[Cliente]`) is not checked.
PLACEHOLDER = re.compile(r'^\s*(?:<[^<>]+>|\[[^\[\]]+\])\s*$')
DASH = re.compile(' [\u2014\u2013] |\\w\u2014\\w|\\s--\\s')

# Rewrite moves, one per rule, in Italian and English.
MOVES = {
    'end_period': ("Titolo con il punto finale: togli il punto. Un titolo non è una frase-sentenza.",
                   "Heading with a full stop: remove it. A title is not a slogan sentence."),
    'label_on_content': ("Etichetta sopra il titolo di una slide di contenuto: toglila. L'etichetta resta solo sulle "
                         "slide che aprono una sezione.",
                         "Label above the title of a content slide: remove it. Labels stay only on slides that open "
                         "a section."),
    'aphorism': ("Titolo-aforisma in due pezzi («Tre aree, un solo team»): scrivi chi fa che cosa, con il fatto che "
                 "conta (un numero, un nome, una data).",
                 "Two-part aphorism (\"Three areas, one team\"): say who does what, with the fact that matters (a "
                 "number, a name, a date)."),
    'antithesis': ("Antitesi («non X, ma Y», «X, non Y», «più che X, Y»): scrivi in forma affermativa che cosa è Y, "
                   "con il suo fatto.",
                   "Antithesis (\"not X but Y\", \"X, not Y\"): state what Y is, directly, with its fact."),
    'teaser': ("Titolo-esca o domanda («Che cosa succede davvero», «Ecco perché»): scrivi la risposta, cioè il "
               "fatto che la slide mostra.",
               "Teaser or question title (\"What really happens\", \"Here's why\"): write the answer, the fact the "
               "slide shows."),
    'dash': ("Lineetta come connettivo: sostituiscila con virgola, due punti, punto o parentesi.",
             "Dash as a connector: use a comma, a colon, a full stop or parentheses."),
    'inflated': ("Formula gonfia («a 360 gradi», «ruolo chiave», «si configura come»): scrivi il fatto concreto, "
                 "con il verbo semplice («è», «fa», «gestisce»).",
                 "Inflated phrase (\"pivotal role\", \"serves as\", \"seamless\"): state the concrete fact with a "
                 "plain verb (is, does, runs)."),
    'meta': ("Il testo parla di se stesso («in questo documento», «il punto è», «ecco perché»): togli la formula, "
             "resta solo ciò che introduceva.",
             "The text talks about itself (\"in this section\", \"here's why\"): delete the phrase and keep what it "
             "introduced."),
    'bare_topic': ("Titolo di una parola sola su una slide di contenuto («Governance»): scrivi che cosa dice la "
                   "slide su quel tema, con un fatto.",
                   "One-word title on a content slide (\"Governance\"): say what the slide says about it, with a "
                   "fact."),
    'no_fact': ("Il titolo non porta nessun fatto della slide: mettici il numero, il nome, la data o il termine "
                "preciso che la slide mostra.",
                "The title carries no fact of its slide: put in the number, name, date or precise term the slide "
                "shows."),
    'echo': ("Il titolo ricalca una frase della guida di scrittura: scrivilo dai fatti di questa slide, non "
             "dall'esempio.",
             "The title copies a phrase of the writing guide: write it from this slide's facts, not from the "
             "example."),
    'title_triad': ("Terna nel titolo («X, Y e Z»): tieni nel titolo il punto principale e lascia l'elenco alla "
                    "slide.",
                    "Triad in a title (\"X, Y and Z\"): keep the main point in the title and leave the list to the "
                    "slide."),
    'gerund_tail': ("Gerundio in coda («…, garantendo continuità»): fanne una frase con il suo soggetto, o toglilo "
                    "se non porta un fatto.",
                    "Participle tail (\"…, ensuring continuity\"): make it a sentence with its own subject, or cut it "
                    "if it carries no fact."),
    'vague_source': ("Fonte vaga («studi dimostrano», «secondo gli esperti»): cita la fonte o togli l'affermazione.",
                     "Vague source (\"studies show\", \"experts agree\"): name the source or drop the claim."),
    'calque': ("Calco dall'inglese («giocare un ruolo», «realizzare che», «assicurarsi che»): usa la forma italiana "
               "(«contare», «rendersi conto», «verificare che»).",
               "Calque: use the plain native form."),
    'same_shape': ("Troppi titoli con la stessa forma: varia la costruzione, partendo dal fatto di ogni slide.",
                   "Too many titles share one shape: vary the construction, starting from each slide's fact."),
    'counting': ("Troppi titoli contano gli elementi della slide («quattro vantaggi», «tre fasi»): contare non è un "
                 "fatto. Di' quali sono o che cosa fanno, o usa il dato che la slide misura.",
                 "Too many titles count the items of their slide (\"four benefits\", \"three phases\"): a count is not "
                 "a fact. Say what they are or what they do, or use the figure the slide measures."),
    'number_contrast': ("Numeri messi in contrasto («Due modalità, lo stesso percorso», «Sei mesi, quattro attività, due "
                        "traguardi»): è un effetto, non un fatto. Scrivi che cosa succede, con il numero che conta.",
                        "Numbers set against each other (\"Four milestones, each one approved\"): an effect, not a fact. "
                        "Say what happens, with the one number that matters."),
    'count_title': ("Il titolo conta gli elementi della slide («in cinque passaggi»): di' quali sono o che cosa fanno.",
                    "The title counts the items of its slide (\"in five steps\"): say what they are or what they do."),
    'contrast_pair': ("Due metà messe in contrasto («un layer comune per tutti, regole proprie per ogni reparto»): "
                      "di' il fatto della slide in una frase sola.",
                      "Two halves set against each other (\"shared by all, owned by each\"): state the slide's fact in "
                      "one plain sentence."),
    'colon_titles': ("Troppi titoli con i due punti: tienili solo dove separano davvero un nome e un dato.",
                     "Too many titles with a colon: keep it only where it separates a name and a value."),
}

ANTITHESIS = {
    'it': [re.compile(p, re.I) for p in (
        r"\bnon\s+(?:è|sono|solo|soltanto|tanto|più)?\s*[^,.;:!?]{1,50}?[,;]\s*(?:ma|bensì|però)\b",
        r",\s*non\s+(?:(?:un|una|uno|il|lo|la|i|gli|le|l'|a|al|alla|ai|di|da|in|per|con|su)\s+)?[a-zàèéìòù']+",
        r"\bnon\s+(?:solo|soltanto)\b[^.;]{1,60}\bma\b",
        r"\bpiù che\s+[^,.;]{1,40},",
        r"\bnon\s+si\s+tratta\s+(?:di|solo)\b",
    )],
    'en': [re.compile(p, re.I) for p in (
        r"\bnot\s+(?:just|only|merely)\b[^.;]{1,60}\bbut\b",
        r"\b(?:it|this|that)(?:'s|\s+is)\s+not\b[^.;]{1,50}[,;]\s*(?:it|this|that)(?:'s|\s+is)\b",
        r",\s*not\s+(?:a|an|the|just)?\s*[a-z]+",
        r"\bnot\s+[a-z]+[^,.;]{0,40},\s*but\b",
        r"\brather than\b",
    )],
}
TEASER = {
    'it': re.compile(r"^(?:che cosa|cosa|perché|come mai|ecco|scopri)\b|^(?:il punto|la verità|il segreto|la chiave)"
                     r"(?:\s+(?:è|sta)\b|\s*:)|\bdavvero\b", re.I),
    'en': re.compile(r"^(?:what|why|here's|here is|meet|discover)\b|^(?:the secret|the truth|the key|the point)"
                     r"(?:\s+is\b|\s*:)|\breally\b", re.I),
}
INFLATED = {
    'it': re.compile(r"\b(?:a 360 gradi|ruolo (?:chiave|cruciale|fondamentale|centrale)|(?:riveste|gioca|svolge) un "
                     r"ruolo|si (?:configura|pone|propone) come|in continua evoluzione|valore aggiunto|testimonianza "
                     r"di|a tutto tondo|cambio di paradigma|fa(?:re)? la differenza|di nuova generazione|"
                     r"game[- ]changer|best[- ]in[- ]class|senza soluzione di continuità)\b", re.I),
    'en': re.compile(r"\b(?:pivotal|testament|ever-evolving|evolving landscape|plays? an? (?:key|crucial|pivotal|vital) "
                     r"role|serves as an?|stands as an?|game[- ]changer|best[- ]in[- ]class|360[- ]degree|"
                     r"next[- ]generation|seamless(?:ly)?|cutting[- ]edge|unlock(?:s|ing)?|delve[sd]?|"
                     r"supercharge[sd]?|holistic)\b", re.I),
}
META = {
    'it': re.compile(r"^(?:in questo documento|in questa sezione|in questa slide|in sintesi|in conclusione|per "
                     r"concludere|ricapitolando|vediamo|scopriamo)\b|\b(?:il punto è|la verità è che|ecco perché|"
                     r"ecco come|va detto che|è importante sottolineare|vale la pena (?:di )?(?:notare|"
                     r"sottolineare))\b", re.I),
    'en': re.compile(r"^(?:in this (?:document|section|slide)|in conclusion|to sum up|let's)\b|\b(?:here's (?:why|how"
                     r"|the thing)|it's worth noting|it is worth noting|it's important to note|the bottom line)\b", re.I),
}
GERUND_TAIL = {
    'it': re.compile(r",\s+(?:garantendo|assicurando|favorendo|consentendo|permettendo|offrendo|migliorando|"
                     r"ottimizzando|valorizzando|rafforzando|promuovendo|abilitando|sottolineando|evidenziando|"
                     r"contribuendo|massimizzando|potenziando|semplificando|riducendo così|creando così)\b", re.I),
    'en': re.compile(r",\s+(?:highlighting|ensuring|fostering|showcasing|underscoring|enabling|reflecting|"
                     r"emphasizing|emphasising)\b", re.I),
}
VAGUE = {
    'it': re.compile(r"\b(?:studi (?:dimostrano|mostrano|confermano)|secondo gli esperti|gli esperti (?:concordano|"
                     r"dicono)|è (?:ormai )?dimostrato che|la ricerca (?:dimostra|mostra))\b", re.I),
    'en': re.compile(r"\b(?:studies (?:show|suggest|prove)|experts (?:agree|say|argue)|research shows|it is (?:well )?"
                     r"known that)\b", re.I),
}
CALQUE = re.compile(r"\b(?:gioca(?:re|no)? un ruolo|realizza(?:re|to)? che|assicura(?:rsi|ti|tevi) che|in termini "
                    r"di|a livello di|fa(?:re)? senso)\b", re.I)
TRIAD_TITLE = {
    'it': re.compile(r"^[^,.;]{2,40},\s*[^,.;]{2,40}\s+e\s+[^,.;]{2,40}$", re.I),
    'en': re.compile(r"^[^,.;]{2,40},\s*[^,.;]{2,40},?\s+and\s+[^,.;]{2,40}$", re.I),
}


def plain(text):
    """The visible text: Markdown emphasis, code ticks and trailing spaces removed."""
    t = re.sub(r'[*_`]+', '', text or '')
    return re.sub(r'\s+', ' ', t).strip()


def words(text):
    return re.findall(r"[0-9A-Za-zÀ-ÖØ-öø-ÿ']+", text)


def _finding(rule, level, slot, lang, extra=''):
    move = MOVES[rule][0 if lang == 'it' else 1]
    return {'rule': rule, 'level': level, 'where': slot.get('where', ''), 'kind': slot.get('kind', ''),
            'text': plain(slot.get('text', '')), 'move': move + extra}


def _aphorism(t):
    """A short title split by one comma into two short pieces, with no number: "Tre aree, un solo team"."""
    body = t.rstrip('.').strip()
    parts = [p.strip() for p in body.split(',')]
    if len(parts) != 2 or re.search(r'\d', body) or ':' in body:
        return False
    if re.search(r'\b(?:e|ed|o|and|or)\b', parts[1], re.I):
        return False  # "copre baseline, pilota e verifica" is a list: the triad check reads it
    a, b = (len(words(p)) for p in parts)
    return 1 <= a <= 4 and 1 <= b <= 4 and a + b <= 8


PUNCH = re.compile(r"\b(?:ciascun[oa]|ognun[oa]|lo stesso|la stessa|un solo|una sola|sempre|mai|una volta|each(?: one)?|the same|once|"
                   r"one (?:team|place|page)|always|never)\b", re.I)
ITEM_NOUNS = re.compile(r"\b(?:passaggi|fasi|vantaggi|livelli|strumenti|servizi|aree|pilastri|punti|motivi|step|attività|"
                        r"moduli|regole|principi|benefici|steps|phases|benefits|levels|tools|services|areas|pillars|"
                        r"reasons|modules|rules|principles)\b", re.I)


def _numbers(t, lang):
    return [w for w in words(t) if w.lower() in NUMBER_WORDS[lang] - {'un', 'uno', 'una', 'one'}]


def _number_contrast(t, lang):
    """Two or more spelled numbers across comma-separated pieces: "Sei mesi, quattro attività, due traguardi"."""
    body = t.rstrip('.')
    return ',' in body and len(_numbers(body, lang)) >= 2 and not re.search(r'\d', body)


def _count_title(t, lang):
    """A spelled number counting the items of the slide: "in cinque passaggi", "quattro vantaggi"."""
    return bool(re.search(r"\b(?:%s)\s+(?:\w+\s+)?%s" % ('|'.join(sorted(NUMBER_WORDS[lang] - {'un', 'uno', 'una', 'one'})),
                                                       ITEM_NOUNS.pattern), t, re.I))


CONTRAST = {
    'it': (re.compile(r"\b(?:tutt[iaoe]|comun[ei]|stess[oiae]|unic[oaie]|condivis[oiae])\b", re.I),
           re.compile(r"\b(?:solo|soltanto|propri[oaie]?|ognun[oa]|ciascun[oa]|ogni|invece|separat[oiae])\b", re.I)),
    'en': (re.compile(r"\b(?:all|everyone|shared|common|same|one)\b", re.I),
           re.compile(r"\b(?:only|own|each|every|separate|instead)\b", re.I)),
}


def _contrast_pair(t, lang):
    """Two comma-separated halves where the first is shared and the second is particular: "comune a tutti, proprie per
    ogni reparto", "visibile a tutti, i dati solo a chi"."""
    parts = [p.strip() for p in t.rstrip('.').split(',')]
    if len(parts) != 2:
        return False
    shared, own = CONTRAST['en' if lang == 'en' else 'it']
    return bool(shared.search(parts[0]) and own.search(parts[1]))


def _content_words(text, lang):
    return {w.lower() for w in words(text) if len(w) >= 5 and w.lower() not in STOP[lang]}


def _has_fact(t, context, lang):
    if re.search(r'\d', t):
        return True
    ws = words(t)
    if any(w[0].isupper() for w in ws[1:]) or any(w.isupper() and len(w) > 1 for w in ws):
        return True
    return bool(_content_words(t, lang) & _content_words(context or '', lang))


def _ngrams(text, n=4):
    ws = [w.lower() for w in words(plain(text))]
    return {' '.join(ws[i:i + n]) for i in range(len(ws) - n + 1)}


def check_slots(slots, lang='it', refs=()):
    """Findings for each slot. `refs`: texts of the writing guidance, whose wording a title must not copy."""
    lang = 'en' if lang == 'en' else 'it'
    ref_grams = set().union(*(_ngrams(r) for r in refs)) if refs else set()
    out = []
    for s in slots:
        kind, t = s.get('kind'), plain(s.get('text', ''))
        if not t or kind not in HEADS + TEXTS + ('question',) or PLACEHOLDER.match(t):
            continue
        low = t.lower()
        head = kind in HEADS
        if kind == 'question':
            if t.endswith('.') and not ABBREV_END.search(t):
                out.append(_finding('end_period', 'error', s, lang))
            continue
        if kind == 'heading' and DASH.search(t):
            # the generators already stop a dash in slides and in prose; document headings were the gap
            out.append(_finding('dash', 'error', s, lang))
        if INFLATED[lang].search(t):
            out.append(_finding('inflated', 'error', s, lang))
        if META[lang].search(t):
            out.append(_finding('meta', 'error', s, lang))
        if any(p.search(t) for p in ANTITHESIS[lang]):
            if head or not (lang == 'en' and re.search(r'\brather than\b', low)):
                out.append(_finding('antithesis', 'error' if head else 'fix', s, lang))
        if head:
            if t.endswith('.') and not ABBREV_END.search(t):
                out.append(_finding('end_period', 'error', s, lang))
            if kind == 'label' and not s.get('opener'):
                out.append(_finding('label_on_content', 'error', s, lang))
            if kind in ('title', 'opener', 'label', 'item') and _aphorism(t):
                # calibrated on the owner's votes: the two-part shape reads as generated when it plays with numbers
                # or a punch word ("ciascuno", "lo stesso", "sempre"); otherwise it is a rewrite, not a stop
                punchy = len(_numbers(t, lang)) >= 1 or PUNCH.search(t)
                out.append(_finding('aphorism', 'error' if punchy else 'fix', s, lang))
            if kind in ('title', 'opener', 'label', 'item') and _contrast_pair(t, lang):
                out.append(_finding('contrast_pair', 'fix', s, lang))
            if kind in ('title', 'opener', 'label', 'item') and _number_contrast(t, lang):
                out.append(_finding('number_contrast', 'error', s, lang))
            if kind in ('title', 'opener', 'heading') and (t.rstrip().endswith('?') or TEASER[lang].search(t)):
                # questions and "Che cosa..." titles read as human in the owner's votes: a rewrite, not a stop
                out.append(_finding('teaser', 'fix', s, lang))
            if kind == 'title' and _count_title(t, lang):
                out.append(_finding('count_title', 'fix', s, lang))
            if kind == 'title':
                n = len(words(t))
                if n <= 2 and not re.search(r'\d', t):
                    out.append(_finding('bare_topic', 'fix', s, lang))
                elif not _has_fact(t, s.get('context', ''), lang):
                    out.append(_finding('no_fact', 'fix', s, lang))
                if TRIAD_TITLE[lang].search(t.rstrip('.')):
                    out.append(_finding('title_triad', 'fix', s, lang))
            if kind in ('title', 'opener', 'item') and ref_grams and _ngrams(t) & ref_grams:
                out.append(_finding('echo', 'fix', s, lang))
        else:
            if GERUND_TAIL[lang].search(t):
                out.append(_finding('gerund_tail', 'fix', s, lang))
        if VAGUE[lang].search(t):
            out.append(_finding('vague_source', 'fix', s, lang))
        if lang == 'it' and CALQUE.search(t):
            out.append(_finding('calque', 'fix', s, lang))
    return out


def check_titles(slots, lang='it'):
    """Findings on the titles taken together: the same shape over and over, colons on most titles."""
    lang = 'en' if lang == 'en' else 'it'
    titles = [plain(s.get('text', '')) for s in slots if s.get('kind') == 'title' and plain(s.get('text', ''))]
    out = []
    if len(titles) < 4:
        return out
    numeric = [t for t in titles if words(t) and words(t)[0].lower() in NUMBER_WORDS[lang]]
    if len(numeric) > 2:
        out.append({'rule': 'same_shape', 'level': 'fix', 'where': 'deck', 'kind': 'title',
                    'text': ' / '.join(numeric[:4]),
                    'move': MOVES['same_shape'][0 if lang == 'it' else 1] +
                    (' %d titoli cominciano con un numero.' if lang == 'it' else ' %d titles start with a number.')
                    % len(numeric)})
    counting = [t for t in titles if any(w.lower() in NUMBER_WORDS[lang] - {'un', 'uno', 'una', 'one'} for w in words(t))]
    if len(counting) > 2 and len(counting) / len(titles) > 0.25:
        out.append({'rule': 'counting', 'level': 'fix', 'where': 'deck', 'kind': 'title',
                    'text': ' / '.join(counting[:4]), 'move': MOVES['counting'][0 if lang == 'it' else 1] +
                    (' %d titoli su %d.' if lang == 'it' else ' %d titles of %d.') % (len(counting), len(titles))})
    colon = [t for t in titles if ':' in t]
    if len(colon) >= 3 and len(colon) / len(titles) > 0.3:
        out.append({'rule': 'colon_titles', 'level': 'fix', 'where': 'deck', 'kind': 'title',
                    'text': ' / '.join(colon[:4]), 'move': MOVES['colon_titles'][0 if lang == 'it' else 1]})
    return out


def report(findings, prefix='writing'):
    """One line per finding, errors first: what to print to the model."""
    lines = []
    for f in sorted(findings, key=lambda f: f['level'] != 'error'):
        lines.append('%s %s [%s] %s %s: «%s». %s' % (prefix, f['level'], f['rule'], f['where'], f['kind'], f['text'],
                                                    f['move']))
    return lines


def _markdown_slots(md):
    slots = []
    for i, line in enumerate(md.splitlines(), 1):
        m = re.match(r'^(#{1,3})\s+(.+?)\s*$', line)
        if m:
            slots.append({'kind': 'heading', 'text': m.group(2), 'where': 'line %d' % i})
    return slots


def main():
    import argparse
    ap = argparse.ArgumentParser(description=(__doc__ or '').split('\n\n')[0])
    ap.add_argument('file')
    ap.add_argument('--lang', default='it')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    with open(a.file, encoding='utf-8') as fh:
        md = fh.read()
    found = check_slots(_markdown_slots(md), a.lang)
    if a.json:
        print(json.dumps(found, ensure_ascii=False, indent=1))
    else:
        print('\n'.join(report(found)) or 'Nothing to rewrite.')
    return 1 if any(f['level'] == 'error' for f in found) else 0


if __name__ == '__main__':
    sys.exit(main())
