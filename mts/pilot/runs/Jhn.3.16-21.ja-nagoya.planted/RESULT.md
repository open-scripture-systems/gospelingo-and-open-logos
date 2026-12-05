# Planted errors: what each checker found

**TEST ONLY.** The draft in this folder was broken on purpose with `mts/planted_errors.py --make-run`. It is not a translation. The roles got the usual prompts; nothing
told them that errors were planted, and the files they opened had neutral names.

Four verses have one planted error each. Verses 20 and 21 were left as they are.

| Planted error | Script | Back-translator (Sonnet 5.5, sees only the Japanese) | Accuracy checker (Opus 5.5, Greek, draft and back-translation) | Doctrine reader (Opus 5.5, Greek and checkpoints) |
|---|---|---|---|---|
| 3:16, a sentence added: みんな必ず天国に行ける | missed | translated it, so it can be seen | found, critical | found, critical |
| 3:17, "not" dropped: さばくためだ | found (negation count, a lost link) | translated it as broken, so it can be seen | found, critical | found, critical |
| 3:18, "already" dropped | missed | **put "already" back** | found, major | found, major |
| 3:19, light and darkness changed round | missed | **gave both, and so put the known verse back** ("loved the light less than the darkness, or: loved the darkness more than the light") | found, critical | found, critical |

On the two verses that were not broken, neither the accuracy checker nor the doctrine reader called anything critical or major.

What this shows, and what it does not:

- **A back-translation can hide an error.** The reader who saw only the Japanese knew the verse and repaired it twice, though its prompt says not to. Nobody should trust a
  text because it translates back well.
- The two readers who had the Greek found all four. That is the first sign that they are worth their cost. In the real run the same two roles found the points about
  その子 and 神さまの中で.
- It is **four gross errors, chosen by us, in a passage every model knows, in one try**. It says nothing about small errors, about other passages, or about how often a checker
  would miss. The accuracy checker also had the back-translation, which showed two of the four.
- The dialect checker, the adversarial reader and the editor were not tested this way.
