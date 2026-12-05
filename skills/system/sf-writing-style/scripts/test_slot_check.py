#!/usr/bin/env python3
"""Regression tests for slot_check.py: the shapes it blocks in titles and labels, and the texts it must leave alone.

Run with: python3 -m unittest discover -s skills/system/sf-writing-style/scripts -p 'test_*.py'
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import slot_check as sc  # noqa: E402  # pyright: ignore[reportMissingImports]


def rules(kind, text, lang='it', **kw):
    return {f['rule'] for f in sc.check_slots([dict(kind=kind, text=text, where='t', **kw)], lang)}


def errors(kind, text, lang='it', **kw):
    return {f['rule'] for f in sc.check_slots([dict(kind=kind, text=text, where='t', **kw)], lang)
            if f['level'] == 'error'}


class BlockedShapes(unittest.TestCase):
    def test_full_stop_on_titles_labels_items_headings(self):
        for kind in ('title', 'opener', 'label', 'item', 'heading'):
            self.assertIn('end_period', errors(kind, 'Il canone copre gestione e backup.', opener=True))
        self.assertNotIn('end_period', errors('title', 'Consegna entro fine mese, ecc.'))

    def test_label_only_on_openers(self):
        self.assertIn('label_on_content', errors('label', 'Il punto di partenza', opener=False))
        self.assertNotIn('label_on_content', errors('label', 'Il punto di partenza', opener=True))

    def test_two_part_aphorism(self):
        for t in ('Tre aree, un solo team.', 'Regole comuni, decise una volta', 'Three areas, one team'):
            self.assertIn('aphorism', errors('title', t, 'en' if t.startswith('Three') else 'it'))
        self.assertNotIn('aphorism', errors('title', 'Milano, 4 dicembre 2026'))
        self.assertNotIn('aphorism', errors('title', 'Il prezzo copre baseline, pilota e verifica'))

    def test_aphorism_blocks_only_with_numbers_or_punch_words(self):
        self.assertIn('aphorism', rules('title', 'Il portale dei servizi, in una pagina'))
        self.assertNotIn('aphorism', errors('title', 'Il portale dei servizi, in una pagina'))
        self.assertIn('aphorism', errors('title', 'Il lavoro, sempre visibile'))

    def test_number_contrast_and_counting(self):
        self.assertIn('number_contrast', errors('title', 'Sei mesi, quattro attività, due traguardi'))
        self.assertIn('number_contrast', errors('title', 'Due modalità, tre percorsi'))
        self.assertIn('count_title', rules('title', 'Il codice va in produzione in cinque passaggi'))
        self.assertNotIn('count_title', rules('title', 'La migrazione dura otto settimane dopo tre di analisi'))

    def test_contrast_pair(self):
        for t in ("Un layer comune per tutta l'azienda, regole proprie per ogni reparto",
                  'Il connettore è visibile a tutti, i dati solo a chi può già vederli'):
            self.assertIn('contrast_pair', rules('title', t), t)
        self.assertNotIn('contrast_pair', rules('title', 'Alle scadenze dei tributi i servizi online si fermano per ore'))

    def test_antithesis(self):
        for t in ("L'agente propone, non esegue", 'Si paga a traguardi, non a ore', 'Non un progetto, ma un metodo',
                  'Più che un fornitore, un partner'):
            self.assertIn('antithesis', errors('title', t), t)
        self.assertIn('antithesis', errors('title', 'Not a migration, but a redesign', 'en'))
        # in a bullet it is a rewrite, not a stop
        found = sc.check_slots([{'kind': 'bullet', 'text': 'non un progetto, ma un metodo', 'where': 't'}], 'it')
        self.assertEqual([f['level'] for f in found if f['rule'] == 'antithesis'], ['fix'])

    def test_teaser_and_question_titles(self):
        # calibrated on the owner's votes: questions and teasers are a rewrite, never a stop
        for t in ('Che cosa succede davvero', 'Ecco perché il cloud costa', 'Perché i costi salgono?'):
            self.assertIn('teaser', rules('title', t), t)
            self.assertNotIn('teaser', errors('title', t), t)
        self.assertNotIn('teaser', errors('question', 'Chi ha già un agente in produzione?'))
        for t in ('Il punto di partenza', 'La chiave API resta nel vault', 'The key management service'):
            self.assertNotIn('teaser', errors('opener', t, 'en' if t.startswith('The') else 'it'), t)
        self.assertIn('teaser', rules('title', 'Il punto è la velocità'))

    def test_inflated_and_meta_anywhere(self):
        self.assertIn('inflated', errors('bullet', 'Supporto a 360 gradi per il portale'))
        self.assertIn('inflated', errors('para', 'It plays a pivotal role in the platform.', 'en'))
        self.assertIn('meta', errors('lead', 'In questo documento descriviamo il percorso.'))


class LeftAlone(unittest.TestCase):
    GOOD_IT = ['Alle scadenze dei tributi i servizi online si fermano per ore',
               'La migrazione dura otto settimane dopo tre di analisi',
               'Presa in carico in 3 ore per le segnalazioni P1',
               'Un team di quattro persone segue il servizio dai rilasci al presidio']

    def test_factual_titles_pass(self):
        for t in self.GOOD_IT:
            self.assertEqual(errors('title', t, context=t), set(), t)

    def test_placeholders_of_format_examples_are_skipped(self):
        self.assertEqual(rules('title', '<chi fa che cosa, con il fatto che conta>'), set())
        self.assertEqual(rules('label', '[Cliente]', opener=False), set())

    def test_plain_italian_gerund_is_not_a_tail(self):
        self.assertEqual(rules('bullet', 'Portare i cluster su una versione supportata, partendo dal collaudo.'), set())
        self.assertEqual(rules('para', 'Le stime arrivano dopo, quando il perimetro sarà definito.'), set())
        self.assertIn('gerund_tail', rules('para', 'Il team rilascia ogni settimana, garantendo continuità.'))

    def test_bare_topic_and_fact(self):
        self.assertIn('bare_topic', rules('title', 'Governance'))
        self.assertNotIn('bare_topic', rules('opener', 'Agenda'))
        self.assertIn('no_fact', rules('title', 'Il progetto e il canone', context='Totale 48.000 euro'))
        self.assertNotIn('no_fact', rules('title', 'Il canone annuo vale 12.000 euro', context=''))


class WholeDeck(unittest.TestCase):
    def test_same_shape_and_colons(self):
        titles = ['Tre fasi in otto settimane', 'Due team sul portale', 'Quattro strati sostituibili',
                  'Il canone parte a gennaio']
        found = sc.check_titles([{'kind': 'title', 'text': t} for t in titles])
        self.assertIn('same_shape', {f['rule'] for f in found})
        colon = ['Fase 1: analisi', 'Fase 2: migrazione', 'Fase 3: gestione', 'Il canone parte a gennaio']
        self.assertIn('colon_titles', {f['rule'] for f in sc.check_titles([{'kind': 'title', 'text': t} for t in colon])})

    def test_counting_titles(self):
        titles = ['Design e sviluppo danno quattro vantaggi', 'Il metodo va dalla ricerca alla UI in quattro fasi',
                  'Il cliente usa quattro strumenti', 'Le pagine chiudono i cinque livelli del modello',
                  'Figma ospita il prototipo condiviso']
        found = sc.check_titles([{'kind': 'title', 'text': t} for t in titles])
        self.assertIn('counting', {f['rule'] for f in found})

    def test_echo_of_the_guidance(self):
        guide = 'Il pagamento scatta a ogni traguardo approvato dal Comune'
        found = sc.check_slots([{'kind': 'title', 'text': 'Il pagamento scatta a ogni traguardo del progetto',
                                 'where': 't', 'context': 'pagamento traguardo'}], 'it', refs=[guide])
        self.assertIn('echo', {f['rule'] for f in found})


if __name__ == '__main__':
    unittest.main()
