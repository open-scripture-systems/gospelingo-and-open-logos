"""MTS stage (d): stage (b) JSON + a reader profile -> a recontextualized DRAFT rendering via the Claude API.

  python3 mts/render.py mts/pilot/stage_b/Mrk.1.1-15.json mts/profiles/en-general.json --out draft.json
  python3 mts/render.py STAGE_B PROFILE --dry-run      # print the assembled prompt; no API call, no SDK needed

The API call needs the `anthropic` package and credentials (ANTHROPIC_API_KEY or an `ant auth login` profile).
It has not been run against the live API in the pilot (no credentials in that session); see mts/pilot/README.md.
Every output is a DRAFT, NOT SCRIPTURE, and goes to human review (stage e). validate() checks the shape and the
added-word marks; it does not judge faithfulness.
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROMPT = os.path.join(HERE, 'prompts', 'render_v1.md')
PROMPT_WITH_CONTEXT = os.path.join(HERE, 'prompts', 'render_v2.md')  # used when a passage context (stage b2) is given
MODEL = 'claude-opus-5-5'
BRACKETS = re.compile(r'\[[^\[\]]*\]|［[^［］]*］')
FORBIDDEN = ('\u2014',)  # em dash


def load_prompt(path=PROMPT):
    text = open(path, encoding='utf-8').read()
    body = text.split('\n=== SYSTEM ===\n', 1)[1]
    system, user = body.split('\n=== USER ===\n', 1)
    return system.strip(), user.strip()


def slim_stage_b(stage_b, notes=True):
    """Keep what the model needs; drop per-word fields it does not (translit, raw morph code, origins)."""
    verses = []
    for v in stage_b['verses']:
        verses.append({
            'ref': v['ref'],
            'base_text': v['stage_a']['base_text'],
            'variants': [{k: x[k] for k in ('greek', 'in_base', 'missing_from', 'alternative_reading') if k in x}
                         for x in v['stage_a']['variants']],
            'clauses': [{'greek': c['greek'],
                         'words': [[w['greek'], w['lemma'], w['strong'], w['sense'], w['gloss_in_context'], w['grammar']]
                                   for w in c['words']]}
                        for c in v['stage_b']['clauses']],
            'context_notes': ['[%s] %s' % (n.get('source', 'curated'), n['note']) for n in v['stage_b']['context_notes']],
            'checkpoints': [{'id': c['id'], 'question': c['question']} for c in v['stage_b']['checkpoints']],
        })
        if not notes:  # the drafting side of the pipeline: no CC BY-SA material (mts/roles/README.md, licence)
            del verses[-1]['context_notes']
    return {'passage': stage_b['passage'], 'base_text': stage_b['base_text'],
            'word_columns': ['greek', 'lemma', 'strong', 'sense', 'gloss_in_context', 'grammar'], 'verses': verses}


def build_messages(stage_b, profile, prompt_path=None, context=None, keyterms=None):
    system, user = load_prompt(prompt_path or (PROMPT_WITH_CONTEXT if context else PROMPT))
    if context:
        import passage_context
        user = (user.replace('{{PASSAGE_CONTEXT}}', json.dumps(passage_context.slim(context), ensure_ascii=False))
                    .replace('{{KEY_TERMS}}', json.dumps(keyterms or [], ensure_ascii=False)))
    user = (user.replace('{{READER_PROFILE}}', json.dumps(profile, ensure_ascii=False, indent=1))
                .replace('{{STAGE_B}}', json.dumps(slim_stage_b(stage_b), ensure_ascii=False)))
    return system, [{'role': 'user', 'content': user}]


def key_terms(profile, stage_b):
    """The key-term list (preface P3) for this profile's edition, only the terms that stand in the passage."""
    path = os.path.join(HERE, 'keyterms', '%s.json' % profile['language_code'].split('-')[0])
    if not os.path.exists(path):
        return []
    data = json.load(open(path, encoding='utf-8'))
    edition = profile.get('keyterm_edition', profile['language_code'])
    here = {w['strong'] for v in stage_b['verses'] for c in v['stage_b']['clauses'] for w in c['words']}
    return [{'strong': t['strong'], 'lemma': t['lemma'], 'english': t['english'],
             'rendering': t['editions'][edition]['rendering']}
            for t in data['terms'] if set(t['strong']) & here and edition in t['editions']]


def validate(draft, stage_b):
    """Problems a script can see. An empty list means only that the shape is right, not that the draft is faithful."""
    problems = []
    want = [v['ref'] for v in stage_b['verses']]
    got = [v.get('ref') for v in draft.get('verses', [])]
    if got != want:
        problems.append('verse refs differ from stage (b): missing %s, extra %s'
                        % (sorted(set(want) - set(got)), sorted(set(got) - set(want))))
    cps = {v['ref']: {c['id'] for c in v['stage_b']['checkpoints']} for v in stage_b['verses']}
    for v in draft.get('verses', []):
        text, ref = v.get('text', ''), v.get('ref')
        if not text.strip():
            problems.append('%s: empty text' % ref)
        spans = BRACKETS.findall(text)
        if sorted(spans) != sorted(v.get('added', [])):
            problems.append('%s: bracketed spans %s do not match "added" %s' % (ref, spans, v.get('added', [])))
        for ch in FORBIDDEN:
            if ch in json.dumps(v, ensure_ascii=False):
                problems.append('%s: contains a forbidden dash character' % ref)
        answered = {a.get('id') for a in v.get('checkpoint_answers', [])}
        if ref in cps and not cps[ref] <= answered:
            problems.append('%s: checkpoints not answered: %s' % (ref, sorted(cps[ref] - answered)))
    return problems


def parse_json_reply(text):
    text = text.strip()
    if text.startswith('```'):
        text = text.split('\n', 1)[1].rsplit('```', 1)[0]
    return json.loads(text)


def call_claude(system, messages, effort='high'):  # pragma: no cover - needs network and credentials
    import anthropic  # imported here so tests and --dry-run need no SDK
    client = anthropic.Anthropic()
    # output_config (effort) and fallbacks go through extra_body so this works on SDK versions that predate the
    # named parameters. fallbacks "default" re-runs a declined request on a fallback model inside the same call.
    with client.beta.messages.stream(
        model=MODEL,
        max_tokens=64000,
        system=system,
        messages=messages,
        thinking={'type': 'adaptive'},
        betas=['server-side-fallback-2026-07-01'],
        extra_body={'output_config': {'effort': effort}, 'fallbacks': 'default'},
    ) as stream:
        msg = stream.get_final_message()
    if msg.stop_reason == 'refusal':
        raise RuntimeError('the model declined this request: %s' % getattr(msg, 'stop_details', None))
    if msg.stop_reason == 'max_tokens':
        raise RuntimeError('output hit max_tokens; render a shorter passage')
    text = ''.join(b.text for b in msg.content if b.type == 'text')
    return text, msg.model


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('stage_b')
    ap.add_argument('profile')
    ap.add_argument('--context', help='passage context JSON from mts/passage_context.py (stage b2); uses prompt version 2')
    ap.add_argument('--out')
    ap.add_argument('--dry-run', action='store_true', help='print the prompt and exit')
    ap.add_argument('--effort', default='high', choices=['low', 'medium', 'high', 'xhigh', 'max'])
    a = ap.parse_args(argv)
    stage_b = json.load(open(a.stage_b, encoding='utf-8'))
    profile = json.load(open(a.profile, encoding='utf-8'))
    context = json.load(open(a.context, encoding='utf-8')) if a.context else None
    terms = key_terms(profile, stage_b) if context else None
    system, messages = build_messages(stage_b, profile, context=context, keyterms=terms)
    if a.dry_run:
        sys.stdout.write('=== SYSTEM ===\n%s\n\n=== USER ===\n%s\n' % (system, messages[0]['content']))
        return
    text, served_by = call_claude(system, messages, a.effort)
    draft = parse_json_reply(text)
    draft['generated_by'] = {'model_requested': MODEL, 'model_served': served_by, 'prompt': 'mts/prompts/render_v2.md' if context else 'mts/prompts/render_v1.md',
                             'stage': 'd (model-draft)', 'human_review': 'pending'}
    problems = validate(draft, stage_b)
    draft['validation_problems'] = problems
    out = json.dumps(draft, ensure_ascii=False, indent=1)
    if a.out:
        open(a.out, 'w', encoding='utf-8').write(out + '\n')
    else:
        sys.stdout.write(out + '\n')
    if problems:
        sys.stderr.write('validation problems:\n  ' + '\n  '.join(problems) + '\n')


if __name__ == '__main__':
    main()
