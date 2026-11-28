# MTS pilot: side by side, every stage

**DRAFT, NOT SCRIPTURE.** These renderings are a pilot of a method, drafted by a model and not reviewed by any human editor or church. They are not a Bible translation and must not be quoted as Scripture.

No Claude API credentials were available in the pilot session, so render.py was not called. The stage (d) drafts were written by hand in a Claude Code session (Claude Opus 5.5) following mts/prompts/render_v1.md, with the same inputs (stage b) and output shape. Stage (a) and (b) are built by mts/meaning.py from TAGNT.

Stages: (a) base text and variants, (b) source meaning layer (words, notes, checkpoints), (d) recontextualized drafts for two readers, (e) human review (pending for every verse). Stage (c), the reader profiles, is in mts/profiles/. Added words are in [brackets] (English) and ［full-width brackets］ (Japanese). Base text: NA28, as tagged in STEPBible TAGNT. Readings of the other editions are listed under variants. Words are in the order of NA28: where TAGNT marks a word as displaced in that edition, the displacement is applied; for the Byzantine text the order follows the Robinson-Pierpont 2005 text where its words match. Each verse says how its order was found (stage_a.word_order), and every edition's displacements stay listed under variants (word_order_by_edition).

Source of Greek data: Greek text, editions, glosses and grammar: STEPBible TAGNT, Tyndale House Cambridge, CC BY 4.0, https://STEPBible.github.io/STEPBible-Data

Context notes: Context notes are a modified derivative of unfoldingWord Translation Notes and Translation Words (CC BY-SA 4.0; the original work by unfoldingWord is available from https://www.unfoldingword.org/utn and https://www.unfoldingword.org/utw) and use MACULA Greek Linguistic Datasets, available at https://github.com/Clear-Bible/macula-greek/ (CC BY 4.0), whose Greek words are the SBLGNT (https://github.com/LogosBible/SBLGNT, CC BY 4.0, Society of Biblical Literature and Logos Bible Software) with Berean interlinear glosses (public domain). This file is shared under CC BY-SA 4.0. Each note names its source: [TN] unfoldingWord Translation Notes, [TW] unfoldingWord Translation Words, [MACULA] OSS wording over MACULA Greek data, [OSS note, not sourced] written for this pilot. Source ids are in mts/context_notes.json.

## Luke 1:1-4

### Luk.1.1

**(a) Base text:** Ἐπειδήπερ πολλοὶ ἐπεχείρησαν ἀνατάξασθαι διήγησιν περὶ τῶν πεπληροφορημένων ἐν ἡμῖν πραγμάτων,


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| Ἐπειδήπερ | ἐπειδήπερ | G1895 | since | conjunction |
| πολλοὶ | πολύς | G4183 | much | adjective, nominative plural masculine |
| ἐπεχείρησαν | ἐπιχειρέω | G2021 | to attempt | verb, aorist active indicative, third person plural |
| ἀνατάξασθαι | ἀνατάσσω | G0392 | to compile | verb, aorist middle deponent infinitive |
| διήγησιν | διήγησις | G1335 | narrative | noun, accusative singular feminine |
| περὶ | περί | G4012 | about | preposition |
| τῶν | ὁ | G3588 | the/this/who | article, genitive plural neuter |
| πεπληροφορημένων | πληροφορέω | G4135 | to fulfill | verb, perfect passive participle, genitive plural neuter |
| ἐν | ἐν | G1722 | in/on/among | preposition |
| ἡμῖν | ἐγώ | G3165 | I/we | personal pronoun, first person dative plural |
| πραγμάτων, | πρᾶγμα | G4229 | thing | noun, genitive plural neuter |

**(b) Context notes** (unreviewed):
- [OSS note, not sourced] genre: Luke opens like a Greek historian (compare the prefaces of Josephus and Thucydides): a careful account of real events, checked against eyewitnesses.

**(b) Checkpoints:** ADD-NOTHING, KEEP-HISTORY

**(d) en-general:** Since many have set out to put together an account of the events that have been fulfilled among us,
- note: Luke writes like a careful historian: real events, checked with eyewitnesses.

**(d) ja-seeker:** わたしたちの間で成し遂げられた出来事について、これまで多くの人が、順序立てた記録をまとめようと取りかかってきましたので、
- note: ルカは、目撃者に確かめた実際の出来事を、歴史家のように書いています。

**(e) Human review:** pending

### Luk.1.2

**(a) Base text:** καθὼς παρέδοσαν ἡμῖν οἱ ἀπ᾽ ἀρχῆς αὐτόπται καὶ ὑπηρέται γενόμενοι τοῦ λόγου,


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| καθὼς | καθώς | G2531 | as/just as | conjunction |
| παρέδοσαν | παραδίδωμι | G3860 | to deliver | verb, aorist active indicative, third person plural |
| ἡμῖν | ἐγώ | G3165 | I/we | personal pronoun, first person dative plural |
| οἱ | ὁ | G3588 | the/this/who | article, nominative plural masculine |
| ἀπ᾽ | ἀπό | G0575 | away from | preposition |
| ἀρχῆς | ἀρχή | G0746 | beginning | noun, genitive singular feminine |
| αὐτόπται | αὐτόπτης | G0845 | eyewitness | noun, nominative plural masculine |
| καὶ | καί | G2532 | and | conjunction |
| ὑπηρέται | ὑπηρέτης | G5257 | servant | noun, nominative plural masculine |
| γενόμενοι | γίνομαι | G1096 | to be | verb, aorist middle deponent participle, nominative plural masculine |
| τοῦ | ὁ | G3588 | the/this/who | article, genitive singular masculine |
| λόγου, | λόγος | G3056 | word | noun, genitive singular masculine |

**(b) Context notes** (unreviewed):
- [TN] figs metonymy: οἱ ... αὐτόπται ... γενόμενοι: The term eyewitnesses describes people who saw something happen personally, “with their own eyes.” The term describes such people by reference to something associated with sight, the eye. Alternate translation: [who … saw these things personally]
- [TN] figs metonymy: ὑπηρέται ... τοῦ λόγου: Here, word describes the things that the people who brought the message conveyed by using words. Alternate translation: [servants of the message]
- [TN] figs metaphor: ὑπηρέται ... τοῦ λόγου: The people who brought this message were actually serving God by doing that. But Luke describes them as servants of the word, as if they were serving the message from God. Alternate translation: [served God by telling people his message]
- [TW] testimony, testify, witness, eyewitness, evidence (αὐτόπται): When a person gives “testimony” he makes a statement about something he knows, claiming that the statement is true. To “testify” is to give “testimony.” In some places in the Old Testament, “Testimony” refers specifically to the tablets of stone on which Yahweh wrote his ten commandments. From that use it came to refer to God’s law more broadly. Often a person “testifies” about something he has experienced directly. A witness who gives “false testimony” does not tell the truth about what happened.
- [TW] servant, serve, maidservant, young man, young women (ὑπηρέται): A “servant” refers to a person who works for (or obeys) another person, either by choice or by force. A servant was under his master’s direction. In the Bible, “servant” and “slave” are mostly interchangeable terms. The term “serve” generally means to do work for someone, and the concept can be applied in a wide variety of contexts. In the Bible the words “young man” or “young woman” often mean “servant” or “slave.” This meaning will be discerned from context. One indicator of this situation is if the possessive is used, eg. “her young women” which could be translated as “her servants” or “her slaves.”
- [TW] word of God, word of Yahweh, word of the Lord, word of truth, scripture (τοῦ λόγου): In the Bible, the term “word of God” refers to anything that God has communicated to people. This includes spoken and written messages. Jesus is also called “the Word of God.” The term “scriptures” means “writings.” It is only used in the New Testament and refers to the Hebrew scriptures, which is the Old Testament. These writings were God’s message that he had told people to write down so that many years in the future people could still read it. The related terms “word of Yahweh” and “word of the Lord” often refer to a specific message from God that was given to a prophet or other person in the Bible. Sometimes this term occurs as simply “the word” or “my word” or “your word” (when talking about God’s word).
- [MACULA] syntax: predicate (αὐτόπται καὶ ὑπηρέται): MACULA marks "αὐτόπται καὶ ὑπηρέται" (eyewitnesses and servants) as the predicate; the subject is not written as a separate word.

**(b) Checkpoints:** ADD-NOTHING, KEEP-HISTORY

**(d) en-general:** just as those who were eyewitnesses from the beginning and became servants of the message handed [them] down to us.
- note: "The message" (Greek logos, word) is the good news about Jesus.
- for a human to decide: "servants of the message": logos could also be read as "the word" in a fuller sense; "message" chosen for a general reader.

**(d) ja-seeker:** それは、初めから［出来事を］自分の目で見た人たちであり、みことばに仕える者となった人たちが、わたしたちに伝えてくれたとおりです。
- note: 「みことば」は、イエスについてのよい知らせ（福音）のことです。
- for a human to decide: 「みことば」 is church vocabulary; a seeker may need 「この知らせ」. Native Japanese reader to confirm naturalness.

**(e) Human review:** pending

### Luk.1.3

**(a) Base text:** ἔδοξεν κἀμοὶ παρηκολουθηκότι ἄνωθεν πᾶσιν ἀκριβῶς καθεξῆς σοι γράψαι, κράτιστε Θεόφιλε,


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| ἔδοξεν | δοκέω | G1380 | to think | verb, aorist active indicative, third person singular |
| κἀμοὶ | κἀγώ | G1473 | and I | personal pronoun, first person dative singular + conjunction |
| παρηκολουθηκότι | παρακολουθέω | G3877 | to follow | verb, perfect active participle, dative singular masculine |
| ἄνωθεν | ἄνωθεν | G0509 | from above/again | adverb |
| πᾶσιν | πᾶς | G3956 | all | adjective, dative plural neuter |
| ἀκριβῶς | ἀκριβῶς | G0199 | exactly | adverb |
| καθεξῆς | καθεξῆς | G2517 | in order | adverb |
| σοι | σύ | G4771 | you | personal pronoun, second person dative singular |
| γράψαι, | γράφω | G1125 | to write | verb, aorist active infinitive |
| κράτιστε | κράτιστος | G2903 | excellent | adjective, vocative singular masculine |
| Θεόφιλε, | Θεόφιλος | G2321 | Theophilus | noun, vocative singular masculine, name of a person |

**(b) Context notes** (unreviewed):
- [TN] writing background: παρηκολουθηκότι ἄνωθεν πᾶσιν ἀκριβῶς: Luke provides this background information to explain that he was careful to find out exactly what happened. He probably talked to different people who saw what happened to make sure that what he wrote down about these events was correct. Alternate translation: [because I have conducted careful research and interviews]
- [TN] note: κράτιστε Θεόφιλε: Luke is dedicating this work to Theophilus, and within his dedication, this is the conventional personal greeting. If it would be more customary in your language and culture, you could put this greeting in 1:1 at the start of the dedication, at the very beginning of the book. Alternate translation: [To most excellent Theophilus]
- [TN] note: κράτιστε: Luke uses the term most excellent to address Theophilus in a way that shows honor and respect. This may mean that Theophilus was an important government official. In your translation, it would be appropriate to use the form of address that your culture uses for people of high status. Alternate translation: [Honorable]
- [TN] translate names: Θεόφιλε: The name Theophilus means “friend of God.” It may describe this man’s character, or it may have been his actual name. Most translations treat it as a name.
- [MACULA] who the pronouns refer to: MACULA participant referents: σοι (to you) = Θεόφιλε.
- [OSS note, not sourced] orderly account: 'In order' (kathexes) means a well-arranged account, not always strict time order.

**(b) Checkpoints:** ADD-NOTHING, KEEP-HISTORY

**(d) en-general:** it seemed good to me as well, since I have carefully looked into everything from the start, to write [it] out for you in order, most excellent Theophilus,
- note: Theophilus was a real person; "most excellent" was a title of respect for people of rank.
- for a human to decide: "since": the Greek participle could also be read "having followed", not as a reason.
- for a human to decide: anothen: "from the start" (or "for a long time"); "from above" is not meant here.

**(d) ja-seeker:** わたしも、すべてのことを初めから綿密に調べてきましたので、テオフィロ閣下、あなたのために順序正しく書き記すのがよいと思いました。
- note: テオフィロは実在の人物です。「閣下」は、身分の高い人への敬称です。
- for a human to decide: kratiste: 「閣下」 (rank) or 「尊敬する」 (respect). Native Japanese reader to confirm naturalness.

**(e) Human review:** pending

### Luk.1.4

**(a) Base text:** ἵνα ἐπιγνῷς περὶ ὧν κατηχήθης λόγων τὴν ἀσφάλειαν.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| ἵνα | ἵνα | G2443 | in order that/to | conjunction |
| ἐπιγνῷς | ἐπιγινώσκω | G1921 | to come to know | verb, aorist active subjunctive, second person singular |
| περὶ | περί | G4012 | about | preposition |
| ὧν | ὅς, ἥ | G3739 | which | relative pronoun, genitive plural masculine |
| κατηχήθης | κατηχέω | G2727 | to instruct | verb, aorist passive indicative, second person singular |
| λόγων | λόγος | G3056 | word | noun, genitive plural masculine |
| τὴν | ὁ | G3588 | the/this/who | article, accusative singular feminine |
| ἀσφάλειαν.¶ | ἀσφάλεια | G0803 | security | noun, accusative singular feminine |

**(b) Context notes** (unreviewed):
- [TN] figs explicit: ὧν κατηχήθης λόγων: Luke assumes that Theophilus will know that he means what he has been taught about Jesus. Alternate translation: [what people have taught you about Jesus]
- [TW] know, knew, knowledge, known, unknown, distinguish (ἐπιγνῷς): Used in this sense the term “know” and “knowledge” mean generally to understand something. It can also mean to be aware of a fact. The expression “to make known” means to tell information. The term “knowledge” refers to information that people know. It can apply to knowing physical concepts or abstract concepts. To “know about” God means to understand facts about him because of what he has revealed to us. To “know the Law” means to be aware of what God has commanded or to understand what God has instructed in the laws he gave to Moses.
- [MACULA] who the pronouns refer to: MACULA participant referents: ὧν (which) = λόγων.

**(b) Checkpoints:** ADD-NOTHING, KEEP-HISTORY

**(d) en-general:** so that you may know the certainty of the things you were taught.
- note: "Certainty" means firm ground, the opposite of rumor.

**(d) ja-seeker:** それは、あなたがすでに教えを受けた事がらが確かなものであることを、よく知っていただくためです。
- note: 「確か」とは、うわさではなく、しっかりした土台があるということです。

**(e) Human review:** pending

## John 1:1-18

### Jhn.1.1

**(a) Base text:** Ἐν ἀρχῇ ἦν ὁ λόγος, καὶ ὁ λόγος ἦν πρὸς τὸν θεόν, καὶ θεὸς ἦν ὁ λόγος.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| Ἐν | ἐν | G1722 | in/on/among | preposition |
| ἀρχῇ | ἀρχή | G0746 | beginning | noun, dative singular feminine |
| ἦν | εἰμί | G1510 | to be | verb, imperfect active indicative, third person singular |
| ὁ | ὁ | G3588 | the/this/who | article, nominative singular masculine |
| λόγος, | λόγος | G3056 | word | noun, nominative singular masculine |
| καὶ | καί | G2532 | and | conjunction |
| ὁ | ὁ | G3588 | the/this/who | article, nominative singular masculine |
| λόγος | λόγος | G3056 | word | noun, nominative singular masculine |
| ἦν | εἰμί | G1510 | to be | verb, imperfect active indicative, third person singular |
| πρὸς | πρός | G4314 | to/with | preposition |
| τὸν | ὁ | G3588 | the/this/who | article, accusative singular masculine |
| θεόν, | θεός | G2316 | God | noun, accusative singular masculine, title |
| καὶ | καί | G2532 | and | conjunction |
| θεὸς | θεός | G2316 | God | noun, nominative singular masculine, title |
| ἦν | εἰμί | G1510 | to be | verb, imperfect active indicative, third person singular |
| ὁ | ὁ | G3588 | the/this/who | article, nominative singular masculine |
| λόγος. | λόγος | G3056 | word | noun, nominative singular masculine |

**(b) Context notes** (unreviewed):
- [TN] figs explicit: ἐν ἀρχῇ ἦν: This phrase refers to the very earliest time before God created the heavens and the earth. It does not refer to time in the distant past. You could include this information if that would be helpful to your readers. Alternate translation: [Before the beginning of the universe there was] or [Before the universe began there was]
- [TN] guidelines sonofgodprinciples: ὁ λόγος: Here, the Word refers to Jesus. It does not refer to a spoken word. The ULT capitalizes Word to indicate that this is a title for Jesus. Be sure to retain this title in your translation. Use whatever convention your language uses to indicate that this is a title. If “word” is feminine in your language, it could be translated as “the one who is called the Word.” See the discussion in the chapter introduction for more information. Alternate translation: [Jesus, who is the Word]
- [TW] word of God, word of Yahweh, word of the Lord, word of truth, scripture (λόγος): In the Bible, the term “word of God” refers to anything that God has communicated to people. This includes spoken and written messages. Jesus is also called “the Word of God.” The term “scriptures” means “writings.” It is only used in the New Testament and refers to the Hebrew scriptures, which is the Old Testament. These writings were God’s message that he had told people to write down so that many years in the future people could still read it. The related terms “word of Yahweh” and “word of the Lord” often refer to a specific message from God that was given to a prophet or other person in the Bible. Sometimes this term occurs as simply “the word” or “my word” or “your word” (when talking about God’s word).
- [TW] God (τὸν Θεόν): In the Bible, the term “God” refers to the eternal being who created the universe out of nothing. God exists as Father, Son, and Holy Spirit. God’s personal name is “Yahweh.” God has always existed; he existed before anything else existed, and he will continue to exist forever. He is the only true God and has authority over everything in the universe. God is perfectly righteous, infinitely wise, holy, sinless, just, merciful, and loving.
- [MACULA] syntax: predicate (θεὸς): MACULA marks "θεὸς" (God) as the predicate and "ὁ λόγος" (the Word) as the subject.
- [OSS note, not sourced] In the beginning: The opening words repeat Gen 1:1 in the Greek Old Testament, en arche.
- [OSS note, not sourced] grammar of 'the Word was God': Theos without the article stands first for emphasis and says what the Word is (his nature); 'with God' (pros ton theon, with the article) keeps the Word distinct from the Father. It does not mean 'a god'. (MACULA's tree marks theos as the predicate and ho logos as the subject; the reading of that structure here is the OSS note.)

**(b) Checkpoints:** ADD-NOTHING, NIC-ONE-GOD, NIC-SON-IS-GOD

**(d) en-general:** In the beginning was the Word, and the Word was with God, and the Word was God.
- note: "In the beginning" repeats the first words of Genesis.
- note: "The Word" (logos) is a person here: the one who later became flesh (verse 14).

**(d) ja-seeker:** 初めに、ことばがありました。ことばは神とともにありました。ことばは神でした。
- note: ここでの「神」は、多くの神々の一人ではなく、すべてを造られたただひとりの神です。
- note: 「ことば」は人格をもつかたで、14節で人となられたかたです。
- for a human to decide: ことば (hiragana) or 言 (as in 口語訳). Native Japanese reader to confirm naturalness.

**(e) Human review:** pending

### Jhn.1.2

**(a) Base text:** οὗτος ἦν ἐν ἀρχῇ πρὸς τὸν θεόν.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| οὗτος | οὗτος | G3778 | this/he/she/it | demonstrative pronoun, nominative singular masculine |
| ἦν | εἰμί | G1510 | to be | verb, imperfect active indicative, third person singular |
| ἐν | ἐν | G1722 | in/on/among | preposition |
| ἀρχῇ | ἀρχή | G0746 | beginning | noun, dative singular feminine |
| πρὸς | πρός | G4314 | to/with | preposition |
| τὸν | ὁ | G3588 | the/this/who | article, accusative singular masculine |
| θεόν. | θεός | G2316 | God | noun, accusative singular masculine, title |

**(b) Context notes** (unreviewed):
- [TN] figs explicit: ἐν ἀρχῇ: John assumes that his readers will understand that this phrase refers to the very earliest time before God created the heavens and the earth. You could include this information if that would be helpful to your readers. See how you translated this phrase in verse 1. Alternate translation: [before the beginning of the universe] or [before the universe began]
- [TW] God (τὸν Θεόν): In the Bible, the term “God” refers to the eternal being who created the universe out of nothing. God exists as Father, Son, and Holy Spirit. God’s personal name is “Yahweh.” God has always existed; he existed before anything else existed, and he will continue to exist forever. He is the only true God and has authority over everything in the universe. God is perfectly righteous, infinitely wise, holy, sinless, just, merciful, and loving.
- [MACULA] who the pronouns refer to: MACULA participant referents: οὗτος (He) = λόγος (1:1).

**(b) Checkpoints:** ADD-NOTHING, NIC-ONE-GOD, NIC-SON-IS-GOD

**(d) en-general:** He was in the beginning with God.

**(d) ja-seeker:** このかたは、初めに神とともにありました。

**(e) Human review:** pending

### Jhn.1.3

**(a) Base text:** πάντα δι᾽ αὐτοῦ ἐγένετο, καὶ χωρὶς αὐτοῦ ἐγένετο οὐδὲ ἓν ὃ γέγονεν.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| πάντα | πᾶς | G3956 | all | adjective, nominative plural neuter |
| δι᾽ | διά | G1223 | through/because of | preposition |
| αὐτοῦ | αὐτός | G0846 | he/she/it/self | personal pronoun, genitive singular masculine |
| ἐγένετο, | γίνομαι | G1096 | to be | verb, aorist middle deponent indicative, third person singular |
| καὶ | καί | G2532 | and | conjunction |
| χωρὶς | χωρίς | G5565 | without | preposition |
| αὐτοῦ | αὐτός | G0846 | he/she/it/self | personal pronoun, genitive singular masculine |
| ἐγένετο | γίνομαι | G1096 | to be | verb, aorist middle deponent indicative, third person singular |
| οὐδὲ | οὐδέ | G3761 | and not | conjunction, negative |
| ἓν | εἷς | G1520 | one | adjective, nominative singular neuter |
| ὃ | ὅς, ἥ | G3739 | which | relative pronoun, nominative singular neuter |
| γέγονεν. | γίνομαι | G1096 | to be | verb, perfect active indicative, third person singular |

**(b) Context notes** (unreviewed):
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτοῦ (Him) = λόγος (1:1); ὃ (that) = ἕν.

**(b) Checkpoints:** ADD-NOTHING, NIC-NOT-MADE

**(d) en-general:** All things came into being through him, and apart from him not one thing came into being that has come into being.
- for a human to decide: Punctuation: NA28 ends the sentence after "not one thing came into being" and joins "what has come into being" to verse 4 ("What has come into being in him was life"). TAGNT keeps it in verse 3. A human editor decides.

**(d) ja-seeker:** すべてのものは、このかたによってできました。できたもので、このかたによらずにできたものは、一つもありません。
- for a human to decide: Punctuation: NA28 joins "what has come into being" to verse 4. A human editor decides.

**(e) Human review:** pending

### Jhn.1.4

**(a) Base text:** ἐν αὐτῷ ζωὴ ἦν, καὶ ἡ ζωὴ ἦν τὸ φῶς τῶν ἀνθρώπων,


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| ἐν | ἐν | G1722 | in/on/among | preposition |
| αὐτῷ | αὐτός | G0846 | he/she/it/self | personal pronoun, dative singular masculine |
| ζωὴ | ζωή | G2222 | life | noun, nominative singular feminine |
| ἦν, | εἰμί | G1510 | to be | verb, imperfect active indicative, third person singular |
| καὶ | καί | G2532 | and | conjunction |
| ἡ | ὁ | G3588 | the/this/who | article, nominative singular feminine |
| ζωὴ | ζωή | G2222 | life | noun, nominative singular feminine |
| ἦν | εἰμί | G1510 | to be | verb, imperfect active indicative, third person singular |
| τὸ | ὁ | G3588 | the/this/who | article, nominative singular neuter |
| φῶς | φῶς | G5457 | light | noun, nominative singular neuter |
| τῶν | ὁ | G3588 | the/this/who | article, genitive plural masculine |
| ἀνθρώπων, | ἄνθρωπος | G0444 | a human | noun, genitive plural masculine |

**(b) Context notes** (unreviewed):
- [TN] figs explicit: ζωὴ: Here it is best to use a general term for life. If you must use a more specific word, consider that life here could refer to: (1) eternal life, which is the meaning John uses for this term throughout this Gospel. Alternate translation: [the means of receiving eternal life]; or (2) physical life, which would mean that this verse continues the discussion about the creation of the universe in the previous verses. Alternate translation: [the life of all living things]; or (3) both physical life and eternal life. Alternate translation: [the life of all living things and the source of eternal life]
- [TN] figs explicit: καὶ ἡ ζωὴ: Here, the life refers to the same life stated in the previous phrase. You could include this information if that would be helpful to your readers. Alternate translation: [and that life]
- [TN] figs metaphor: τὸ φῶς τῶν ἀνθρώπων: John uses light to refer to God’s truth and goodness. If this might confuse your readers, you could express the meaning plainly. Alternate translation: [the true and good things God has for men]
- [TN] figs possession: τὸ φῶς τῶν ἀνθρώπων: John uses of to indicate to whom the light is given. If this is not clear in your language, you could use a different expression. Alternate translation: [the light given to men]
- [MACULA] syntax: predicate (τὸ φῶς τῶν ἀνθρώπων): MACULA marks "τὸ φῶς τῶν ἀνθρώπων" (the light - of men) as the predicate and "ἡ ζωὴ" (the life) as the subject.
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτῷ (Him) = λόγος (1:1).

**(b) Checkpoints:** ADD-NOTHING

**(d) en-general:** In him was life, and the life was the light of humankind.
- note: Light and life recall God's first acts of creation (Gen 1:3).

**(d) ja-seeker:** このかたのうちにいのちがありました。このいのちは人々の光でした。

**(e) Human review:** pending

### Jhn.1.5

**(a) Base text:** καὶ τὸ φῶς ἐν τῇ σκοτίᾳ φαίνει, καὶ ἡ σκοτία αὐτὸ οὐ κατέλαβεν.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| καὶ | καί | G2532 | and | conjunction |
| τὸ | ὁ | G3588 | the/this/who | article, nominative singular neuter |
| φῶς | φῶς | G5457 | light | noun, nominative singular neuter |
| ἐν | ἐν | G1722 | in/on/among | preposition |
| τῇ | ὁ | G3588 | the/this/who | article, dative singular feminine |
| σκοτίᾳ | σκοτία | G4653 | darkness | noun, dative singular feminine |
| φαίνει, | φαίνω | G5316 | to shine/appear | verb, present active indicative, third person singular |
| καὶ | καί | G2532 | and | conjunction |
| ἡ | ὁ | G3588 | the/this/who | article, nominative singular feminine |
| σκοτία | σκοτία | G4653 | darkness | noun, nominative singular feminine |
| αὐτὸ | αὐτός | G0846 | he/she/it/self | personal pronoun, accusative singular neuter |
| οὐ | οὐ | G3756 | no | particle, negative |
| κατέλαβεν.¶ | καταλαμβάνω | G2638 | to grasp | verb, aorist active indicative, third person singular |

**(b) Context notes** (unreviewed):
- [TN] figs metaphor: τὸ φῶς ... φαίνει: John uses the light shines to refer to God’s truth and goodness being revealed as if it were a light shining. This truth and goodness was revealed to the world by Jesus. He is the embodiment of God’s truth and goodness. If it would be helpful in your language, you could express the meaning plainly or with a simile. Alternate translation: [God reveals his truth and goodness] or [God’s truth and goodness is like a light that shines]
- [TN] figs metaphor: ἐν τῇ σκοτίᾳ ... καὶ ἡ σκοτία: John uses darkness to refer to what is false and evil. It is the spiritual darkness of the people in the world who do not love Jesus. If it would be helpful in your language, you could express the meaning plainly or with a simile. Alternate translation: [in the false and evil world, and that evil world] or [in the evil world that is like a dark place, and that dark place]
- [TN] note: αὐτὸ οὐ κατέλαβεν: The word translated as overcome could also be translated as “understand.” It could mean: (1) the evil forces in the world did not conquer God’s truth and goodness. Alternate translation: [did not conquer it]; or (2) the people in the world who do not know God do not understand his truth and goodness. Alternate translation: [did not comprehend it]; or (3) the evil forces of this world neither conquered nor understood God’s truth and goodness. Alternate translation: [did not conquer or comprehend it]
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτὸ (it) = φῶς.

**(b) Checkpoints:** ADD-NOTHING

**(d) en-general:** The light shines in the darkness, and the darkness did not overcome it.
- for a human to decide: katelaben: "overcome" or "understand, grasp"; both are possible.

**(d) ja-seeker:** 光はやみの中に輝いています。やみは光に打ち勝ちませんでした。
- for a human to decide: katelaben: 「打ち勝つ」 or 「理解する」.

**(e) Human review:** pending

### Jhn.1.6

**(a) Base text:** Ἐγένετο ἄνθρωπος ἀπεσταλμένος παρὰ θεοῦ, ὄνομα αὐτῷ Ἰωάννης.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| Ἐγένετο | γίνομαι | G1096 | to be | verb, aorist middle deponent indicative, third person singular |
| ἄνθρωπος | ἄνθρωπος | G0444 | a human | noun, nominative singular masculine |
| ἀπεσταλμένος | ἀποστέλλω | G0649 | to send | verb, perfect passive participle, nominative singular masculine |
| παρὰ | παρά | G3844 | from with | preposition |
| θεοῦ, | θεός | G2316 | God | noun, genitive singular masculine, title |
| ὄνομα | ὄνομα | G3686 | name | noun, nominative singular neuter |
| αὐτῷ | αὐτός | G0846 | he/she/it/self | personal pronoun, dative singular masculine |
| Ἰωάννης. | Ἰωάννης | G2491 | John | noun, nominative singular masculine, name of a person |

**(b) Context notes** (unreviewed):
- [TN] figs explicit: Ἰωάννης: Here, John refers to Jesus’ cousin, often referred to as “John the Baptist.” It does not refer to the apostle John, who wrote this Gospel. You could include this information if that would be helpful to your readers. Alternate translation: [John the Baptist] or [John the Immerser]
- [TW] God (Θεοῦ): In the Bible, the term “God” refers to the eternal being who created the universe out of nothing. God exists as Father, Son, and Holy Spirit. God’s personal name is “Yahweh.” God has always existed; he existed before anything else existed, and he will continue to exist forever. He is the only true God and has authority over everything in the universe. God is perfectly righteous, infinitely wise, holy, sinless, just, merciful, and loving.
- [TW] John (the Baptist) (Ἰωάννης): John was the son of Zechariah and Elizabeth. Since “John” was a common name, he is often called “John the Baptist” to distinguish him from the other people named John, such as the Apostle John. John was the prophet whom God sent to prepare people to believe in and follow the Messiah. John told people to confess their sins, turn to God, and stop sinning, so that they would be ready to receive the Messiah. John baptized many people in water as a sign that they were sorry for their sins and were turning away from them.
- [MACULA] syntax: predicate (Ἰωάννης): MACULA marks "Ἰωάννης" (was John) as the predicate and "ὄνομα" (the name) as the subject.
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτῷ (to Him) = ἄνθρωπος.

**(b) Checkpoints:** ADD-NOTHING, KEEP-HISTORY, NIC-ONE-GOD

**(d) en-general:** There came a man sent from God; his name was John.
- note: This John is John the Baptist.

**(d) ja-seeker:** 神から遣わされた一人の人が現れました。その名はヨハネです。
- note: このヨハネは「洗礼者ヨハネ」で、この福音書を書いたヨハネとは別の人です。

**(e) Human review:** pending

### Jhn.1.7

**(a) Base text:** οὗτος ἦλθεν εἰς μαρτυρίαν ἵνα μαρτυρήσῃ περὶ τοῦ φωτός, ἵνα πάντες πιστεύσωσιν δι᾽ αὐτοῦ.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| οὗτος | οὗτος | G3778 | this/he/she/it | demonstrative pronoun, nominative singular masculine |
| ἦλθεν | ἔρχομαι | G2064 | to come/go | verb, aorist active indicative, third person singular |
| εἰς | εἰς | G1519 | toward | preposition |
| μαρτυρίαν | μαρτυρία | G3141 | testimony | noun, accusative singular feminine |
| ἵνα | ἵνα | G2443 | in order that/to | conjunction |
| μαρτυρήσῃ | μαρτυρέω | G3140 | to testify | verb, aorist active subjunctive, third person singular |
| περὶ | περί | G4012 | about | preposition |
| τοῦ | ὁ | G3588 | the/this/who | article, genitive singular neuter |
| φωτός, | φῶς | G5457 | light | noun, genitive singular neuter |
| ἵνα | ἵνα | G2443 | in order that/to | conjunction |
| πάντες | πᾶς | G3956 | all | adjective, nominative plural masculine |
| πιστεύσωσιν | πιστεύω | G4100 | to trust (in) | verb, aorist active subjunctive, third person plural |
| δι᾽ | διά | G1223 | through/because of | preposition |
| αὐτοῦ. | αὐτός | G0846 | he/she/it/self | personal pronoun, genitive singular masculine |

**(b) Context notes** (unreviewed):
- [TN] figs metaphor: περὶ τοῦ φωτός: John uses light to refer to the revelation of God’s truth and goodness in Jesus. If it would be helpful in your language, you could express the meaning plainly. Alternate translation: [about Jesus, who revealed the true and good things of God]
- [TN] figs explicit: δι’ αὐτοῦ: John assumes that his readers will understand that through him indicates the means by which everyone might believe in the light. You could include this information if that would be helpful to your readers. Alternate translation: [by means of him]
- [TW] testimony, testify, witness, eyewitness, evidence (μαρτυρίαν): When a person gives “testimony” he makes a statement about something he knows, claiming that the statement is true. To “testify” is to give “testimony.” In some places in the Old Testament, “Testimony” refers specifically to the tablets of stone on which Yahweh wrote his ten commandments. From that use it came to refer to God’s law more broadly. Often a person “testifies” about something he has experienced directly. A witness who gives “false testimony” does not tell the truth about what happened.
- [TW] believe, believer, belief, unbeliever, unbelief (πιστεύσωσιν): The terms “believe” and “believe in” are closely related, but have slightly different meanings: To believe something is to accept or trust that it is true. To believe someone is to acknowledge that what that person has said is true. To “believe in” someone means to “trust in” that person. It means to trust that the person is who he says he is, that he always speaks the truth, and that he will do what he has promised to do.
- [MACULA] who the pronouns refer to: MACULA participant referents: οὗτος (He) = ἄνθρωπος (1:6); αὐτοῦ (him) = ἄνθρωπος (1:6).

**(b) Checkpoints:** ADD-NOTHING

**(d) en-general:** He came as a witness, to testify about the light, so that all might believe through him.

**(d) ja-seeker:** この人は証言するために来ました。光について証言し、すべての人が彼によって信じるようになるためでした。
- for a human to decide: 「証言」 chosen over church word 「証し」 for a seeker.

**(e) Human review:** pending

### Jhn.1.8

**(a) Base text:** οὐκ ἦν ἐκεῖνος τὸ φῶς, ἀλλ᾽ ἵνα μαρτυρήσῃ περὶ τοῦ φωτός.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| οὐκ | οὐ | G3756 | no | particle, negative |
| ἦν | εἰμί | G1510 | to be | verb, imperfect active indicative, third person singular |
| ἐκεῖνος | ἐκεῖνος | G1565 | that | demonstrative pronoun, nominative singular masculine |
| τὸ | ὁ | G3588 | the/this/who | article, nominative singular neuter |
| φῶς, | φῶς | G5457 | light | noun, nominative singular neuter |
| ἀλλ᾽ | ἀλλά | G0235 | but | conjunction |
| ἵνα | ἵνα | G2443 | in order that/to | conjunction |
| μαρτυρήσῃ | μαρτυρέω | G3140 | to testify | verb, aorist active subjunctive, third person singular |
| περὶ | περί | G4012 | about | preposition |
| τοῦ | ὁ | G3588 | the/this/who | article, genitive singular neuter |
| φωτός. | φῶς | G5457 | light | noun, genitive singular neuter |

**(b) Context notes** (unreviewed):
- [TN] figs metaphor: τὸ φῶς ... τοῦ φωτός: See how you translated light in the previous verse. Alternate translation: [Jesus, who revealed the true and good things of God … Jesus]
- [TW] testimony, testify, witness, eyewitness, evidence (μαρτυρήσῃ): When a person gives “testimony” he makes a statement about something he knows, claiming that the statement is true. To “testify” is to give “testimony.” In some places in the Old Testament, “Testimony” refers specifically to the tablets of stone on which Yahweh wrote his ten commandments. From that use it came to refer to God’s law more broadly. Often a person “testifies” about something he has experienced directly. A witness who gives “false testimony” does not tell the truth about what happened.
- [MACULA] syntax: predicate (τὸ φῶς): MACULA marks "τὸ φῶς" (the Light) as the predicate and "ἐκεῖνος" (He) as the subject.
- [MACULA] who the pronouns refer to: MACULA participant referents: ἐκεῖνος (He) = ἄνθρωπος (1:6).

**(b) Checkpoints:** ADD-NOTHING

**(d) en-general:** He himself was not the light, but [he came] to testify about the light.

**(d) ja-seeker:** 彼は光ではありませんでした。ただ光について証言するために［来たのです］。

**(e) Human review:** pending

### Jhn.1.9

**(a) Base text:** ἦν τὸ φῶς τὸ ἀληθινὸν ὃ φωτίζει πάντα ἄνθρωπον ἐρχόμενον εἰς τὸν κόσμον.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| ἦν | εἰμί | G1510 | to be | verb, imperfect active indicative, third person singular |
| τὸ | ὁ | G3588 | the/this/who | article, nominative singular neuter |
| φῶς | φῶς | G5457 | light | noun, nominative singular neuter |
| τὸ | ὁ | G3588 | the/this/who | article, nominative singular neuter |
| ἀληθινὸν | ἀληθινός | G0228 | true | adjective, nominative singular neuter |
| ὃ | ὅς, ἥ | G3739 | which | relative pronoun, nominative singular neuter |
| φωτίζει | φωτίζω | G5461 | to illuminate | verb, present active indicative, third person singular |
| πάντα | πᾶς | G3956 | all | adjective, accusative singular masculine |
| ἄνθρωπον | ἄνθρωπος | G0444 | a human | noun, accusative singular masculine |
| ἐρχόμενον | ἔρχομαι | G2064 | to come/go | verb, present middle or passive deponent participle, accusative singular masculine |
| εἰς | εἰς | G1519 | toward | preposition |
| τὸν | ὁ | G3588 | the/this/who | article, accusative singular masculine |
| κόσμον. | κόσμος | G2889 | world | noun, accusative singular masculine |

**(b) Context notes** (unreviewed):
- [TN] figs metaphor: τὸ φῶς τὸ ἀληθινὸν, ὃ: John uses light to refer to Jesus as the one who both reveals the truth about God and is himself that truth. If it would be helpful in your language, you could express the meaning plainly. Alternate translation: [Jesus, who truly embodied God’s truth, who]
- [TN] figs metaphor: ὃ φωτίζει πάντα ἄνθρωπον: John uses light to refer to God’s truth and goodness. If this might confuse your readers, you could express the meaning plainly. Alternate translation: [which reveals the true and good things of God to all men]
- [TW] world, worldly (κόσμον): The term “world” usually refers to the part of the universe where people live: the earth. The term “worldly” describes the evil values and behaviors of people living in this world. In its most general sense, the term “world” refers to the heavens and the earth, as well as everything in them. In many contexts, “world” actually means “people in the world.” Sometimes it is implied that this refers to the evil people on earth or the people who do not obey God.
- [MACULA] syntax: verb phrase (ἦν ἐρχόμενον): MACULA reads "ἦν ἐρχόμενον" (Was coming) as one verb phrase whose subject is "τὸ φῶς τὸ ἀληθινὸν ὃ φωτίζει πάντα ἄνθρωπον" (the Light - true who enlightens every man).
- [MACULA] who the pronouns refer to: MACULA participant referents: ὃ (who) = φῶς.
- [OSS note, not sourced] coming into the world: MACULA's tree joins 'was ... coming' and makes the light the one coming into the world. The Greek can also attach 'coming into the world' to every person (every person who comes into the world); older English Bibles such as the KJV read it that way.

**(b) Checkpoints:** ADD-NOTHING

**(d) en-general:** The true light, which gives light to every person, was coming into the world.
- for a human to decide: "coming into the world" may go with "the light" (chosen) or with "every person".

**(d) ja-seeker:** すべての人を照らすまことの光が、世に来ようとしていました。
- for a human to decide: "coming into the world" may go with the light (chosen) or with every person.

**(e) Human review:** pending

### Jhn.1.10

**(a) Base text:** ἐν τῷ κόσμῳ ἦν, καὶ ὁ κόσμος δι᾽ αὐτοῦ ἐγένετο, καὶ ὁ κόσμος αὐτὸν οὐκ ἔγνω.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| ἐν | ἐν | G1722 | in/on/among | preposition |
| τῷ | ὁ | G3588 | the/this/who | article, dative singular masculine |
| κόσμῳ | κόσμος | G2889 | world | noun, dative singular masculine |
| ἦν, | εἰμί | G1510 | to be | verb, imperfect active indicative, third person singular |
| καὶ | καί | G2532 | and | conjunction |
| ὁ | ὁ | G3588 | the/this/who | article, nominative singular masculine |
| κόσμος | κόσμος | G2889 | world | noun, nominative singular masculine |
| δι᾽ | διά | G1223 | through/because of | preposition |
| αὐτοῦ | αὐτός | G0846 | he/she/it/self | personal pronoun, genitive singular masculine |
| ἐγένετο, | γίνομαι | G1096 | to be | verb, aorist middle deponent indicative, third person singular |
| καὶ | καί | G2532 | and | conjunction |
| ὁ | ὁ | G3588 | the/this/who | article, nominative singular masculine |
| κόσμος | κόσμος | G2889 | world | noun, nominative singular masculine |
| αὐτὸν | αὐτός | G0846 | he/she/it/self | personal pronoun, accusative singular masculine |
| οὐκ | οὐ | G3756 | no | particle, negative |
| ἔγνω. | γινώσκω | G1097 | to know | verb, aorist active indicative, third person singular |

**(b) Context notes** (unreviewed):
- [TN] figs metonymy: ἐν τῷ κόσμῳ: Here, world refers to the earth on which people live. It does not refer only to the people in the world or to the entire universe. If this might confuse your readers, you could express the meaning plainly. Alternate translation: [on the earth]
- [TN] figs metonymy: ὁ κόσμος: Here, world refers to the universe God created. It does not refer only to the people in the world or only to the earth. If this might confuse your readers, you could express the meaning plainly. Alternate translation: [the whole universe]
- [TN] grammar connect logic contrast: καὶ ὁ κόσμος αὐτὸν οὐκ ἔγνω: Here, and introduces a contrast between what was expected, that the world would recognize its Creator, and what happened, that the world did to do that. Use a natural way in your language for introducing a contrast. Alternate translation: [but the world did not know him] or [yet the world did not know him]
- [TN] figs metonymy: ὁ κόσμος: Here, world refers to the people who lived in it. If this might confuse your readers, you could express the meaning plainly. Alternate translation: [the people in the world]
- [TN] note: οὐκ ἔγνω: Alternate translation: [did not acknowledge]
- [TW] world, worldly (κόσμῳ): The term “world” usually refers to the part of the universe where people live: the earth. The term “worldly” describes the evil values and behaviors of people living in this world. In its most general sense, the term “world” refers to the heavens and the earth, as well as everything in them. In many contexts, “world” actually means “people in the world.” Sometimes it is implied that this refers to the evil people on earth or the people who do not obey God.
- [TW] know, knew, knowledge, known, unknown, distinguish (ἔγνω): Used in this sense the term “know” and “knowledge” mean generally to understand something. It can also mean to be aware of a fact. The expression “to make known” means to tell information. The term “knowledge” refers to information that people know. It can apply to knowing physical concepts or abstract concepts. To “know about” God means to understand facts about him because of what he has revealed to us. To “know the Law” means to be aware of what God has commanded or to understand what God has instructed in the laws he gave to Moses.
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτοῦ (Him) = φῶς (1:9); αὐτὸν (Him) = φῶς (1:9).

**(b) Checkpoints:** ADD-NOTHING, NIC-NOT-MADE

**(d) en-general:** He was in the world, and the world came into being through him, and the world did not know him.
- for a human to decide: The last "and" may carry contrast ("yet"); kept as "and".

**(d) ja-seeker:** このかたは世におられました。世はこのかたによってできたのに、世はこのかたを知りませんでした。
- for a human to decide: のに (contrast) or そして (and).

**(e) Human review:** pending

### Jhn.1.11

**(a) Base text:** εἰς τὰ ἴδια ἦλθεν, καὶ οἱ ἴδιοι αὐτὸν οὐ παρέλαβον.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| εἰς | εἰς | G1519 | toward | preposition |
| τὰ | ὁ | G3588 | the/this/who | article, accusative plural neuter |
| ἴδια | ἴδιος | G2398 | one's own/private | adjective, accusative plural neuter |
| ἦλθεν, | ἔρχομαι | G2064 | to come/go | verb, aorist active indicative, third person singular |
| καὶ | καί | G2532 | and | conjunction |
| οἱ | ὁ | G3588 | the/this/who | article, nominative plural masculine |
| ἴδιοι | ἴδιος | G2398 | one's own/private | adjective, nominative plural masculine |
| αὐτὸν | αὐτός | G0846 | he/she/it/self | personal pronoun, accusative singular masculine |
| οὐ | οὐ | G3756 | no | particle, negative |
| παρέλαβον. | παραλαμβάνω | G3880 | to take | verb, aorist active indicative, third person plural |

**(b) Context notes** (unreviewed):
- [TN] figs explicit: τὰ ἴδια ... οἱ ἴδιοι: Here, his own could refer to: (1) his own people, the nation of Israel. Alternate translation: [his fellow Jews … his fellow Jews]; or (2) his own creation. Alternate translation: [the people he created … the people he created]
- [TN] grammar connect logic contrast: καὶ: Here, and introduces a contrast between what was expected, that his own people would know their Messiah, and what happened, that his own people did not do that. Use a natural way in your language for introducing a contrast. Alternate translation: [but]
- [TN] figs explicit: αὐτὸν οὐ παρέλαβον: John assumes that his readers will understand that receive means to accept a person into one’s presence with friendliness. You could include this information if that would be helpful to your readers. Alternate translation: [did not accept him] or [did not welcome him]
- [TW] receive, welcome, taken up, acceptance (παρέλαβον): The term “receive” generally means to get or accept something that is given, offered, or presented. To “receive” can also mean to suffer or experience something, as in “he received punishment for what he did.” There is also a special sense in which we can “receive” a person. For example, to “receive” guests or visitors means to welcome them and treat them with honor in order to build a relationship with them. To “receive the gift of the Holy Spirit” means we are given the Holy Spirit and welcome him to work in and through our lives.
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτὸν (Him) = φῶς (1:9).

**(b) Checkpoints:** ADD-NOTHING

**(d) en-general:** He came to what was his own, and his own [people] did not receive him.

**(d) ja-seeker:** このかたはご自分のところに来られたのに、ご自分の［民］はこのかたを受け入れませんでした。

**(e) Human review:** pending

### Jhn.1.12

**(a) Base text:** ὅσοι δὲ ἔλαβον αὐτόν, ἔδωκεν αὐτοῖς ἐξουσίαν τέκνα θεοῦ γενέσθαι, τοῖς πιστεύουσιν εἰς τὸ ὄνομα αὐτοῦ,


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| ὅσοι | ὅσος | G3745 | just as/how much | correlative pronoun, nominative plural masculine |
| δὲ | δέ | G1161 | but/and | conjunction |
| ἔλαβον | λαμβάνω | G2983 | to take | verb, aorist active indicative, third person plural |
| αὐτόν, | αὐτός | G0846 | he/she/it/self | personal pronoun, accusative singular masculine |
| ἔδωκεν | δίδωμι | G1325 | to give | verb, aorist active indicative, third person singular |
| αὐτοῖς | αὐτός | G0846 | he/she/it/self | personal pronoun, dative plural masculine |
| ἐξουσίαν | ἐξουσία | G1849 | authority | noun, accusative singular feminine |
| τέκνα | τέκνον | G5043 | child | noun, accusative plural neuter |
| θεοῦ | θεός | G2316 | God | noun, genitive singular masculine, title |
| γενέσθαι, | γίνομαι | G1096 | to be | verb, aorist middle deponent infinitive |
| τοῖς | ὁ | G3588 | the/this/who | article, dative plural masculine |
| πιστεύουσιν | πιστεύω | G4100 | to trust (in) | verb, present active participle, dative plural masculine |
| εἰς | εἰς | G1519 | toward | preposition |
| τὸ | ὁ | G3588 | the/this/who | article, accusative singular neuter |
| ὄνομα | ὄνομα | G3686 | name | noun, accusative singular neuter |
| αὐτοῦ, | αὐτός | G0846 | he/she/it/self | personal pronoun, genitive singular masculine |

**(b) Context notes** (unreviewed):
- [TN] figs explicit: ἔλαβον αὐτόν: Here, received means to accept a person into one’s presence with friendliness. See how you translated this word in the previous verse. Alternate translation: [accepted him] or [welcomed him]
- [TN] note: ἔδωκεν αὐτοῖς ἐξουσίαν: Alternate translation: [he gave to them the right] or [he made it possible for them]
- [TN] figs metaphor: τέκνα Θεοῦ: John uses children to refer to people who love and obey God. The relationship between God and those who love him is like the relationship between a father and his children. Because this is an important concept in the Bible, you should not state the meaning plainly here, but you may use a simile. Alternate translation: [like children who have God as their father]
- [TN] figs metonymy: πιστεύουσιν εἰς τὸ ὄνομα αὐτοῦ: John uses name to refer to Jesus’ identity and everything about him. If this might confuse your readers, you could express the meaning plainly. Alternate translation: [who believed in him]
- [TW] receive, welcome, taken up, acceptance (ἔλαβον): The term “receive” generally means to get or accept something that is given, offered, or presented. To “receive” can also mean to suffer or experience something, as in “he received punishment for what he did.” There is also a special sense in which we can “receive” a person. For example, to “receive” guests or visitors means to welcome them and treat them with honor in order to build a relationship with them. To “receive the gift of the Holy Spirit” means we are given the Holy Spirit and welcome him to work in and through our lives.
- [TW] authority (ἐξουσίαν): The term “authority” usually refers to a position of influence, responsibility, or rule over another person. Kings and other governing rulers have authority over the people they are ruling. The word “authorities” can refer to people, governments, or organizations that have authority over others. The word “authorities” can also refer to spirit beings who have power over people who have not submitted themselves to God’s authority.
- [TW] God (Θεοῦ): In the Bible, the term “God” refers to the eternal being who created the universe out of nothing. God exists as Father, Son, and Holy Spirit. God’s personal name is “Yahweh.” God has always existed; he existed before anything else existed, and he will continue to exist forever. He is the only true God and has authority over everything in the universe. God is perfectly righteous, infinitely wise, holy, sinless, just, merciful, and loving.
- [TW] believe, believer, belief, unbeliever, unbelief (πιστεύουσιν): The terms “believe” and “believe in” are closely related, but have slightly different meanings: To believe something is to accept or trust that it is true. To believe someone is to acknowledge that what that person has said is true. To “believe in” someone means to “trust in” that person. It means to trust that the person is who he says he is, that he always speaks the truth, and that he will do what he has promised to do.
- [MACULA] syntax: predicate (τέκνα θεοῦ): MACULA marks "τέκνα θεοῦ" (children of God) as the predicate; the subject is not written as a separate word.
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτόν (Him) = φῶς (1:9); αὐτοῖς (to them) = ἔλαβον; αὐτοῦ (of Him) = φῶς (1:9).

**(b) Checkpoints:** ADD-NOTHING, NIC-ONE-GOD, CHRIST-ALONE

**(d) en-general:** But to all who received him, to those who believe in his name, he gave the right to become children of God,
- note: "His name" means his person, who he is.

**(d) ja-seeker:** しかし、このかたを受け入れた人々、すなわちその名を信じる人々には、神の子どもとなる権利をお与えになりました。
- note: 「名」は、そのかたご自身、そのかたがどなたであるかを表します。

**(e) Human review:** pending

### Jhn.1.13

**(a) Base text:** οἳ οὐκ ἐξ αἱμάτων οὐδὲ ἐκ θελήματος σαρκὸς οὐδὲ ἐκ θελήματος ἀνδρὸς ἀλλ᾽ ἐκ θεοῦ ἐγεννήθησαν.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| οἳ | ὅς, ἥ | G3739 | which | relative pronoun, nominative plural masculine |
| οὐκ | οὐ | G3756 | no | particle, negative |
| ἐξ | ἐκ | G1537 | out from | preposition |
| αἱμάτων | αἷμα | G0129 | blood | noun, genitive plural neuter |
| οὐδὲ | οὐδέ | G3761 | and not | conjunction, negative |
| ἐκ | ἐκ | G1537 | out from | preposition |
| θελήματος | θέλημα | G2307 | will/desire | noun, genitive singular neuter |
| σαρκὸς | σάρξ | G4561 | flesh | noun, genitive singular feminine |
| οὐδὲ | οὐδέ | G3761 | and not | conjunction, negative |
| ἐκ | ἐκ | G1537 | out from | preposition |
| θελήματος | θέλημα | G2307 | will/desire | noun, genitive singular neuter |
| ἀνδρὸς | ἀνήρ | G0435 | man | noun, genitive singular masculine |
| ἀλλ᾽ | ἀλλά | G0235 | but | conjunction |
| ἐκ | ἐκ | G1537 | out from | preposition |
| θεοῦ | θεός | G2316 | God | noun, genitive singular masculine, title |
| ἐγεννήθησαν. | γεννάω | G1080 | to beget | verb, aorist passive indicative, third person plural |

**(b) Context notes** (unreviewed):
- [TN] figs explicit: οἳ: Here the ones refers to the children of God mentioned in the previous verse. If it would be misunderstood for your readers, you could state this explicitly, as in the UST.
- [TN] figs metaphor: οἳ οὐκ ἐξ αἱμάτων ... ἐγεννήθησαν: John uses born to describe God changing a person from being spiritually dead to being spiritually alive when they believe in Jesus. John recorded Jesus referring to this change as being “born again” in 3:3. If it would be helpful in your language, you could use an expression that indicates spiritual rebirth rather than physical birth. Alternate translation: [These were born spiritually, not from blood]
- [TN] figs metaphor: οὐκ ἐξ αἱμάτων ... ἐγεννήθησαν: Here, bloods refers to the bloodlines or genetic contributions of both parents of a child. If this might confuse your readers, you could express the meaning plainly. Alternate translation: [were not born from human bloodlines] or [were not born from human decent]
- [TN] note: ἐξ: Here, from could refer to any of the following: (1) the means by which God’s children are born. Alternate translation, as in the UST: [by]; or (2) the source from which God’s children are born. Alternate translation: [of]; or (3) the cause of the birth of God’s children. Alternate translation: [as a result of]
- [TN] note: ἐκ: Again, from could refer to any of the following: (1) the means by which God’s children are born. Alternate translation, as in the UST: [by]; or (2) the source from which God’s children are born. Alternate translation: [of]; or (3) the cause of the birth of God’s children. Alternate translation: [as a result of]
- [TN] figs metonymy: ἐκ θελήματος σαρκὸς: John is using the term flesh to refer to a human being, which is made of flesh. If this might confuse your readers, you could express the meaning plainly. Alternate translation: [from the human will]
- [TN] note: ἐκ: Again, from could refer to any of the following: (1) the means by which God’s children are born. Alternate translation, as in the UST: [by]; or (2) the source from which God’s children are born. Alternate translation: [of]; or (3) the cause of the birth of God’s children. Alternate translation: [as a result of]
- [TN] note: ἐκ θελήματος ἀνδρὸς: The term a man used here refers specifically to an adult male person and may also be translated as “husband.” In this verse it refers to a father’s desire to have a child like himself. Alternate translation: [from the will of a husband]
- [TN] note: ἐκ: The word from could refer to any of the following: (1) the means by which God’s children are born. Alternate translation, as in the UST: [by]; or (2) the source from which God’s children are born. Alternate translation: [of]; or (3) the cause of the birth of God’s children. Alternate translation: [as a result of]
- [TW] born again, born of God, new birth (ἐγεννήθησαν): The term “born again” was first used by Jesus to describe what it means for God to change a person from being dead spiritually to being alive spiritually. The terms “born of God” and “born of the Spirit” also refer to a person being given new spiritual life. All humans are born spiritually dead and are given a “new birth” when they accept Jesus Christ as their Savior. At the moment of the spiritual new birth, God’s Holy Spirit begins to live in the new believer and empowers him to produce good spiritual fruit in his life. It is God’s work to cause a person to be born again and become his child.
- [TW] God (Θεοῦ): In the Bible, the term “God” refers to the eternal being who created the universe out of nothing. God exists as Father, Son, and Holy Spirit. God’s personal name is “Yahweh.” God has always existed; he existed before anything else existed, and he will continue to exist forever. He is the only true God and has authority over everything in the universe. God is perfectly righteous, infinitely wise, holy, sinless, just, merciful, and loving.
- [MACULA] who the pronouns refer to: MACULA participant referents: οἳ (who) = ἔλαβον (1:12).

**(b) Checkpoints:** ADD-NOTHING, NIC-ONE-GOD, NIC-INCARNATION

**(d) en-general:** who were born not of blood, nor of the will of the flesh, nor of the will of a man, but of God.
- note: Three ways people were thought to belong to a family: descent, natural desire, a husband's decision.
- for a human to decide: andros: "a man" or "a husband".

**(d) ja-seeker:** この人々は、血によってでも、肉の望むところによってでも、人の望むところによってでもなく、神によって生まれたのです。
- note: 「血」「肉」「人の望み」は、家系や人間の思いによって家族になるという当時の考え方を指します。
- for a human to decide: 「肉の望むところ」 may be opaque to a seeker. Native Japanese reader to confirm naturalness.

**(e) Human review:** pending

### Jhn.1.14

**(a) Base text:** καὶ ὁ λόγος σὰρξ ἐγένετο καὶ ἐσκήνωσεν ἐν ἡμῖν, καὶ ἐθεασάμεθα τὴν δόξαν αὐτοῦ, δόξαν ὡς μονογενοῦς παρὰ πατρός, πλήρης χάριτος καὶ ἀληθείας.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| καὶ | καί | G2532 | and | conjunction |
| ὁ | ὁ | G3588 | the/this/who | article, nominative singular masculine |
| λόγος | λόγος | G3056 | word | noun, nominative singular masculine |
| σὰρξ | σάρξ | G4561 | flesh | noun, nominative singular feminine |
| ἐγένετο | γίνομαι | G1096 | to be | verb, aorist middle deponent indicative, third person singular |
| καὶ | καί | G2532 | and | conjunction |
| ἐσκήνωσεν | σκηνόω | G4637 | to dwell | verb, aorist active indicative, third person singular |
| ἐν | ἐν | G1722 | in/on/among | preposition |
| ἡμῖν, | ἐγώ | G3165 | I/we | personal pronoun, first person dative plural |
| καὶ | καί | G2532 | and | conjunction |
| ἐθεασάμεθα | θεάομαι | G2300 | to look at | verb, aorist middle deponent indicative, first person plural |
| τὴν | ὁ | G3588 | the/this/who | article, accusative singular feminine |
| δόξαν | δόξα | G1391 | glory | noun, accusative singular feminine |
| αὐτοῦ, | αὐτός | G0846 | he/she/it/self | personal pronoun, genitive singular masculine |
| δόξαν | δόξα | G1391 | glory | noun, accusative singular feminine |
| ὡς | ὡς | G5613 | which/how | particle |
| μονογενοῦς | μονογενής | G3439 | unique | adjective, genitive singular masculine |
| παρὰ | παρά | G3844 | from with | preposition |
| πατρός, | πατήρ | G3962 | father | noun, genitive singular masculine, title |
| πλήρης | πλήρης | G4134 | full | adjective, nominative singular masculine |
| χάριτος | χάρις | G5485 | grace | noun, genitive singular feminine |
| καὶ | καί | G2532 | and | conjunction |
| ἀληθείας.¶ | ἀλήθεια | G0225 | truth | noun, genitive singular feminine |

**(b) Context notes** (unreviewed):
- [TN] guidelines sonofgodprinciples: ὁ λόγος: The phrase the Word refers to Jesus. It does not refer to a spoken word. ULT indicates this by capitalizing Word to indicate that this is a title for Jesus. Use whatever convention your language uses to indicate that this is a name. If “word” is feminine in your language, it could be translated as “the one who is called the Word.” See how you translated this phrase in John 1:1. Alternate translation: [Jesus, the Word]
- [TN] figs synecdoche: σὰρξ ἐγένετο: Here, flesh represents “a person” or “a human being.” If this might confuse your readers, you could express the meaning plainly. Alternate translation: [became human] or [became a human being]
- [TN] figs explicit: μονογενοῦς παρὰ πατρός: The phrase the One and Only refers to Jesus. You could include this information if that would be helpful to your readers. Alternate translation: [of the One and Only from the Father, Jesus,]
- [TN] guidelines sonofgodprinciples: μονογενοῦς: Here and throughout John’s Gospel, the phrase the One and Only is a title for Jesus that could refer to: (1) Jesus being unique as the only member of his kind. Alternate translation: [the Unique One]; or (2) Jesus being the only child of his Father. Alternate translation: [the Only Begotten One]
- [TN] figs explicit: παρὰ πατρός: The implication is that the phrase from the Father means that Jesus came to the world from the presence of God the Father. You could include this information if that would be helpful to your readers.
- [TN] guidelines sonofgodprinciples: πατρός: Father is an important title for God.
- [TN] figs metaphor: πλήρης χάριτος καὶ ἀληθείας: John uses full of to describe Jesus fully possessing a quality, as if grace and truth were objects that could fill a person. If this might confuse you readers, you could express the meaning plainly. Alternate translation: [fully possessing grace and truth]
- [TW] word of God, word of Yahweh, word of the Lord, word of truth, scripture (λόγος): In the Bible, the term “word of God” refers to anything that God has communicated to people. This includes spoken and written messages. Jesus is also called “the Word of God.” The term “scriptures” means “writings.” It is only used in the New Testament and refers to the Hebrew scriptures, which is the Old Testament. These writings were God’s message that he had told people to write down so that many years in the future people could still read it. The related terms “word of Yahweh” and “word of the Lord” often refer to a specific message from God that was given to a prophet or other person in the Bible. Sometimes this term occurs as simply “the word” or “my word” or “your word” (when talking about God’s word).
- [TW] glory, glorious, glorify (τὴν δόξαν): The term “glory” is a general term for a family of concepts including value, worth, importance, honor, splendor, or majesty. The term “glorify” means to ascribe glory to someone or something, or to show or tell how glorious something or someone is. In the Bible, the term “glory” is especially used to describe God, who is more valuable, more worthy, more important, more honorable, more splendid, and more majestic than anyone or anything in the universe. Everything about his character reveals his glory. People can glorify God by telling about the wonderful things he has done. They can also glorify God by living in accordance with God’s character, because doing so shows to others his value, worth, importance, honor, splendor, and majesty. The expression to “glory in” means to boast about or take pride in something.
- [TW] God the Father, heavenly Father, Father (πατρός): The terms “God the Father” and “heavenly Father” refer to Yahweh, the one true God. Another term with the same meaning is “Father,” used most often when Jesus was referring to him. God exists as God the Father, God the Son, and God the Holy Spirit. Each one is fully God, and yet they are only one God. This is a mystery that mere humans cannot fully understand. God the Father sent God the Son (Jesus) into the world and he sends the Holy Spirit to his people. Anyone who believes in God the Son becomes a child of God the Father, and God the Holy Spirit comes to live in that person. This is another mystery that human beings cannot fully understand.
- [TW] grace, gracious (χάριτος): The word “grace” refers to help or blessing that is given to someone who has not earned it. The term “gracious” describes someone who shows grace to others. God’s grace toward sinful human beings is a gift that is freely given. The concept of grace also refers to being kind and forgiving to someone who has done wrong or hurtful things. The expression to “find grace” is an expression that means to receive help and mercy from God. Often it includes the meaning that God is pleased with someone and helps him.
- [MACULA] syntax: predicate (σὰρξ): MACULA marks "σὰρξ" (flesh) as the predicate and "ὁ λόγος" (the Word) as the subject.
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτοῦ (of Him) = λόγος.
- [OSS note, not sourced] dwelt: Skenoo, 'to pitch a tent, dwell', echoes the tabernacle (Greek skene), the tent where God's glory dwelt among Israel in the wilderness.

**(b) Checkpoints:** ADD-NOTHING, KEEP-HISTORY, NIC-INCARNATION, TRINITY, CHRIST-ALONE

**(d) en-general:** And the Word became flesh and lived among us, and we saw his glory, glory as of the only [Son] from the Father, full of grace and truth.
- note: "Lived" is literally "pitched his tent", recalling the tent where God's glory dwelt with Israel (Exod 40:34).

**(d) ja-seeker:** ことばは人となって、わたしたちの間に住まわれました。わたしたちはこのかたの栄光を見ました。父のみもとからのひとり子としての栄光です。このかたは恵みと真理に満ちておられました。
- note: 「人となって」は、ギリシア語では「肉となって」です。見せかけではなく、本当の肉体をもつ人間になられたということです。
- note: 「住まわれた」は、直訳では「天幕を張った」で、神の栄光が宿った幕屋を思い出させます。

**(e) Human review:** pending

### Jhn.1.15

**(a) Base text:** Ἰωάννης μαρτυρεῖ περὶ αὐτοῦ καὶ κέκραγεν λέγων· οὗτος ἦν ὃν εἶπον· ὁ ὀπίσω μου ἐρχόμενος ἔμπροσθέν μου γέγονεν, ὅτι πρῶτός μου ἦν.

- variant: ὃν (base word; other reading: ὁ (o=ho) <the> - G3588=T-NSM in: WH)
- variant: εἶπον· (base word; other reading: εἰπών (o=eipōn) having said - G2036=V-2AAP-NSM in: WH)

**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| Ἰωάννης | Ἰωάννης | G2491 | John | noun, nominative singular masculine, name of a person |
| μαρτυρεῖ | μαρτυρέω | G3140 | to testify | verb, present active indicative, third person singular |
| περὶ | περί | G4012 | about | preposition |
| αὐτοῦ | αὐτός | G0846 | he/she/it/self | personal pronoun, genitive singular masculine |
| καὶ | καί | G2532 | and | conjunction |
| κέκραγεν | κράζω | G2896 | to cry | verb, perfect active indicative, third person singular |
| λέγων· | λέγω | G3004 | to speak | verb, present active participle, nominative singular masculine |
| οὗτος | οὗτος | G3778 | this/he/she/it | demonstrative pronoun, nominative singular masculine |
| ἦν | εἰμί | G1510 | to be | verb, imperfect active indicative, third person singular |
| ὃν | ὅς, ἥ | G3739 | which | relative pronoun, accusative singular masculine |
| εἶπον· | ἔπω, ἐρῶ, εἶπον | G2036 | to say | verb, aorist active indicative, first person singular |
| ὁ | ὁ | G3588 | the/this/who | article, nominative singular masculine |
| ὀπίσω | ὀπίσω | G3694 | after | preposition |
| μου | ἐγώ | G3165 | I/we | personal pronoun, first person genitive singular |
| ἐρχόμενος | ἔρχομαι | G2064 | to come/go | verb, present middle or passive deponent participle, nominative singular masculine |
| ἔμπροσθέν | ἔμπροσθεν | G1715 | before | preposition |
| μου | ἐγώ | G3165 | I/we | personal pronoun, first person genitive singular |
| γέγονεν, | γίνομαι | G1096 | to be | verb, perfect active indicative, third person singular |
| ὅτι | ὅτι | G3754 | that/since | conjunction |
| πρῶτός | πρῶτος | G4413 | first | adjective, nominative singular masculine |
| μου | ἐγώ | G3165 | I/we | personal pronoun, first person genitive singular |
| ἦν. | εἰμί | G1510 | to be | verb, imperfect active indicative, third person singular |

**(b) Context notes** (unreviewed):
- [TN] figs pastforfuture: Ἰωάννης μαρτυρεῖ περὶ αὐτοῦ: To call attention to a development in the story, John uses the present tense in past narration. If it would not be natural to do that in your language, you can use the past tense in your translation. Alternate translation: [John testified about him]
- [TN] figs metaphor: ὁ ὀπίσω μου ἐρχόμενος: John is speaking about Jesus. The phrase coming after me means that John’s ministry has already started, and Jesus’ ministry will start later. If it would be helpful to your readers, you could state this plainly. Alternate translation: [He who starts his ministry after I have done so]
- [TN] note: ἔμπροσθέν μου γέγονεν: Alternate translation: [is more important than I am] or [is superior to me]
- [TN] figs metaphor: ὅτι πρῶτός μου ἦν: Here, before me means that Jesus existed earlier in time than John. This does not mean that Jesus is more important because he is older than John in human years. Jesus is greater and more important than John because he is God the Son, who has always existed. Alternate translation: [for he existed before I was born]
- [TW] John (the Baptist) (Ἰωάννης): John was the son of Zechariah and Elizabeth. Since “John” was a common name, he is often called “John the Baptist” to distinguish him from the other people named John, such as the Apostle John. John was the prophet whom God sent to prepare people to believe in and follow the Messiah. John told people to confess their sins, turn to God, and stop sinning, so that they would be ready to receive the Messiah. John baptized many people in water as a sign that they were sorry for their sins and were turning away from them.
- [TW] testimony, testify, witness, eyewitness, evidence (μαρτυρεῖ): When a person gives “testimony” he makes a statement about something he knows, claiming that the statement is true. To “testify” is to give “testimony.” In some places in the Old Testament, “Testimony” refers specifically to the tablets of stone on which Yahweh wrote his ten commandments. From that use it came to refer to God’s law more broadly. Often a person “testifies” about something he has experienced directly. A witness who gives “false testimony” does not tell the truth about what happened.
- [TW] cry, cry out, outcry (κέκραγεν): The terms “cry” or “cry out” usually mean to say something loudly or urgently. Someone can “cry out” in pain, distress, anger, or fear, often with the intent of asking for help. The phrase “cry out” can mean to shout or to call out with the intent of asking for help. The terms “cry” or “cry out” can also mean to pray. This term could also be translated as “exclaim loudly” or “urgently ask for help,” depending on the context.
- [MACULA] syntax: predicate (πρῶτός): MACULA marks "πρῶτός" (before) as the predicate; the subject is not written as a separate word.
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτοῦ (Him) = λόγος (1:14); Οὗτος (This) = λόγος (1:14); μου (me) = Ἰωάννης; μου (over me) = Ἰωάννης.

**(b) Checkpoints:** ADD-NOTHING, KEEP-HISTORY

**(d) en-general:** John testifies about him and has cried out, saying, "This was the one of whom I said, 'He who comes after me ranks ahead of me, because he was before me.'"

**(d) ja-seeker:** ヨハネはこのかたについて証言し、大声でこう言っています。「『わたしの後から来るかたは、わたしにまさるかたです。わたしより先におられたからです』とわたしが言ったのは、このかたのことです。」

**(e) Human review:** pending

### Jhn.1.16

**(a) Base text:** ὅτι ἐκ τοῦ πληρώματος αὐτοῦ ἡμεῖς πάντες ἐλάβομεν καὶ χάριν ἀντὶ χάριτος.

- variant: ὅτι (base word; other reading: Καὶ (T=Kai) and - G2532=CONJ in: TR+Byz)

**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| ὅτι | ὅτι | G3754 | that/since | conjunction |
| ἐκ | ἐκ | G1537 | out from | preposition |
| τοῦ | ὁ | G3588 | the/this/who | article, genitive singular neuter |
| πληρώματος | πλήρωμα | G4138 | fulfillment | noun, genitive singular neuter |
| αὐτοῦ | αὐτός | G0846 | he/she/it/self | personal pronoun, genitive singular masculine |
| ἡμεῖς | ἐγώ | G3165 | I/we | personal pronoun, first person nominative plural |
| πάντες | πᾶς | G3956 | all | adjective, nominative plural masculine |
| ἐλάβομεν | λαμβάνω | G2983 | to take | verb, aorist active indicative, first person plural |
| καὶ | καί | G2532 | and | conjunction |
| χάριν | χάρις | G5485 | grace | noun, accusative singular feminine |
| ἀντὶ | ἀντί | G0473 | for | preposition |
| χάριτος. | χάρις | G5485 | grace | noun, genitive singular feminine |

**(b) Context notes** (unreviewed):
- [TN] grammar connect logic result: ὅτι: For introduces the reason why John said that Jesus is “full of grace and truth” in verse 14. Alternate translation: [We can say that Jesus is full of grace and truth because]
- [TN] note: πάντες ἐλάβομεν καὶ χάριν: Alternate translation: [have all received, that is, grace] or [have all received, namely, grace]
- [TN] note: χάριν ἀντὶ χάριτος: Here, after could mean: (1) the second “grace” replaces the first “grace,” which is the most common use for this word. This meaning could indicate that the first “grace” refers to “the law” and the second “grace” refers to “Grace and truth” in the next verse. Alternate translation: [grace in place of grace] or [grace instead of grace]; or (2) the second “grace” is in addition to the first “grace.” Alternate translation: [grace in addition to] or [grace upon grace]
- [TW] receive, welcome, taken up, acceptance (ἐλάβομεν): The term “receive” generally means to get or accept something that is given, offered, or presented. To “receive” can also mean to suffer or experience something, as in “he received punishment for what he did.” There is also a special sense in which we can “receive” a person. For example, to “receive” guests or visitors means to welcome them and treat them with honor in order to build a relationship with them. To “receive the gift of the Holy Spirit” means we are given the Holy Spirit and welcome him to work in and through our lives.
- [TW] grace, gracious (χάριν): The word “grace” refers to help or blessing that is given to someone who has not earned it. The term “gracious” describes someone who shows grace to others. God’s grace toward sinful human beings is a gift that is freely given. The concept of grace also refers to being kind and forgiving to someone who has done wrong or hurtful things. The expression to “find grace” is an expression that means to receive help and mercy from God. Often it includes the meaning that God is pleased with someone and helps him.
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτοῦ (of Him) = λόγος (1:14).

**(b) Checkpoints:** ADD-NOTHING

**(d) en-general:** For from his fullness we have all received, indeed grace upon grace.
- for a human to decide: anti charitos: "grace upon grace" or "grace in place of grace" (the new grace replacing the old).

**(d) ja-seeker:** わたしたちはみな、このかたの満ちあふれる豊かさから受けたのです。恵みの上に、さらに恵みを。
- for a human to decide: anti: 「恵みの上に恵み」 or 「恵みに代わる恵み」.

**(e) Human review:** pending

### Jhn.1.17

**(a) Base text:** ὅτι ὁ νόμος διὰ Μωϋσέως ἐδόθη, ἡ χάρις καὶ ἡ ἀλήθεια διὰ Ἰησοῦ Χριστοῦ ἐγένετο.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| ὅτι | ὅτι | G3754 | that/since | conjunction |
| ὁ | ὁ | G3588 | the/this/who | article, nominative singular masculine |
| νόμος | νόμος | G3551 | law | noun, nominative singular masculine |
| διὰ | διά | G1223 | through/because of | preposition |
| Μωϋσέως | Μωϋσῆς, Μωσῆς | G3475 | Moses | noun, genitive singular masculine, name of a person |
| ἐδόθη, | δίδωμι | G1325 | to give | verb, aorist passive indicative, third person singular |
| ἡ | ὁ | G3588 | the/this/who | article, nominative singular feminine |
| χάρις | χάρις | G5485 | grace | noun, nominative singular feminine |
| καὶ | καί | G2532 | and | conjunction |
| ἡ | ὁ | G3588 | the/this/who | article, nominative singular feminine |
| ἀλήθεια | ἀλήθεια | G0225 | truth | noun, nominative singular feminine |
| διὰ | διά | G1223 | through/because of | preposition |
| Ἰησοῦ | Ἰησοῦς | G2424 | Jesus/Joshua | noun, genitive singular masculine, name of a person |
| Χριστοῦ | Χριστός | G5547 | Christ | noun, genitive singular masculine, title |
| ἐγένετο.¶ | γίνομαι | G1096 | to be | verb, aorist middle deponent indicative, third person singular |

**(b) Context notes** (unreviewed):
- [TN] grammar connect logic contrast: ὁ νόμος διὰ Μωϋσέως ἐδόθη, ἡ χάρις καὶ ἡ ἀλήθεια διὰ Ἰησοῦ Χριστοῦ ἐγένετο: John placed the two sentences in this verse next to each other without any connecting word in order to show a contrast between the law of Moses and the grace and truth of Jesus. This does not mean that the law of Moses did not have grace and truth. Rather, John is indicating that the grace and truth revealed by Jesus is more complete than that revealed in the law of Moses. Although God revealed himself and his will through the law of Moses, he did so much more clearly though Jesus, who is God in human form. Alternate translation: [the law was given through Moses. In contrast, grace and truth came about through Jesus Christ]
- [TW] law, law of Moses, law of Yahweh, law of God (νόμος): Most simply, the term “law” refers to a rule or instruction that should be followed. In the Bible, the term “law” is often used generally to refer to anything and everything God wants his people to obey and do. The specific term “law of Moses” refers to the commandments and instructions that God gave Moses for the Israelites to obey. Depending on the context, the “law” can refer to: the Ten Commandments that God wrote on stone tablets for the Israelites The phrase “the Law and the Prophets” is used in the New Testament to refer to the Hebrew scriptures (or “Old Testament”)
- [TW] Moses (Μωϋσέως): Moses was a prophet and leader of the Israelite people for over 40 years. He was the leader of the Israelite people when they came out of Egypt, as described in the book of Exodus. When Moses was a baby, Moses’ parents put him in a basket in the reeds of the Nile River to hide him from the Egyptian Pharaoh. Moses’ sister Miriam watched over him there. Moses’ life was spared when the pharaoh’s daughter found him and took him to the palace to raise him as her son. God chose Moses to free the Israelites from slavery in Egypt and to lead them to the Promised Land. After the Israelites’ escape from Egypt and while they were wandering in the desert, God gave Moses two stone tablets with the Ten Commandments written on them.
- [TW] grace, gracious (ἡ χάρις): The word “grace” refers to help or blessing that is given to someone who has not earned it. The term “gracious” describes someone who shows grace to others. God’s grace toward sinful human beings is a gift that is freely given. The concept of grace also refers to being kind and forgiving to someone who has done wrong or hurtful things. The expression to “find grace” is an expression that means to receive help and mercy from God. Often it includes the meaning that God is pleased with someone and helps him.
- [TW] Jesus, Jesus Christ, Christ Jesus (Ἰησοῦ): Jesus is God’s Son. The name “Jesus” means “Yahweh saves.” The term “Christ” is a title that means “anointed one” and is another word for Messiah. The two names are often combined as “Jesus Christ” or “Christ Jesus.” These names emphasize that God’s Son is the Messiah, who came to save people from being punished eternally for their sins. In a miraculous way, the Holy Spirit caused the eternal Son of God to be born as a human being. His mother was told by an angel to call him “Jesus” because he was destined to save people from their sins. Jesus did many miracles that revealed that he is God and that he is the Christ, or the Messiah.
- [TW] Christ, Messiah (Χριστοῦ): The terms “Messiah” and “Christ” mean “Anointed One” and refer to Jesus, God’s Son. Both “Messiah” and “Christ” are used in the New Testament to refer to God’s Son, whom God the Father appointed to rule as king over his people, and to save them from sin and death. In the Old Testament, the prophets wrote prophecies about the Messiah hundreds of years before he came to earth. Often a word meaning “anointed (one)” is used in the Old Testament to refer to the Messiah who would come.

**(b) Checkpoints:** ADD-NOTHING, KEEP-HISTORY, CHRIST-ALONE, MESSIAH-SON, NO-ANTI-JUDAISM

**(d) en-general:** For the law was given through Moses; grace and truth came through Jesus Christ.
- note: The law is the Law of Moses, God's gift to Israel. There is no "but" in the Greek.
- note: "Christ" is the title Messiah, the promised King.

**(d) ja-seeker:** 律法はモーセを通して与えられ、恵みと真理はイエス・キリストを通して来たからです。
- note: 「律法」は、神がモーセを通してイスラエルに与えた教えです。ギリシア語に「しかし」はありません。
- note: 「キリスト」は名字ではなく「メシア（油を注がれた王）」という称号です。

**(e) Human review:** pending

### Jhn.1.18

**(a) Base text:** Θεὸν οὐδεὶς ἑώρακεν πώποτε· μονογενὴς θεὸς ὁ ὢν εἰς τὸν κόλπον τοῦ πατρός, ἐκεῖνος ἐξηγήσατο.

- variant: ὁ (in Tyn+TR+Byz)
- variant: θεὸς (base word; other reading: υἱός (T=huios) son - G5207=N-NSM in: Tyn+TR+Byz)

**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| Θεὸν | θεός | G2316 | God | noun, accusative singular masculine, title |
| οὐδεὶς | οὐδείς | G3762 | none | adjective, nominative singular masculine |
| ἑώρακεν | ὁράω | G3708 | to see | verb, perfect active indicative, third person singular |
| πώποτε· | πώποτε | G4455 | ever | adverb |
| μονογενὴς | μονογενής | G3439 | unique | adjective, nominative singular masculine |
| θεὸς | θεός | G2316 | God | noun, nominative singular masculine, title |
| ὁ | ὁ | G3588 | the/this/who | article, nominative singular masculine |
| ὢν | εἰμί | G1510 | to be | verb, present active participle, nominative singular masculine |
| εἰς | εἰς | G1519 | toward | preposition |
| τὸν | ὁ | G3588 | the/this/who | article, accusative singular masculine |
| κόλπον | κόλπος | G2859 | bosom | noun, accusative singular masculine |
| τοῦ | ὁ | G3588 | the/this/who | article, genitive singular masculine |
| πατρός, | πατήρ | G3962 | father | noun, genitive singular masculine, title |
| ἐκεῖνος | ἐκεῖνος | G1565 | that | demonstrative pronoun, nominative singular masculine |
| ἐξηγήσατο. | ἐξηγέομαι | G1834 | to tell | verb, aorist middle deponent indicative, third person singular |

**(b) Context notes** (unreviewed):
- [TN] guidelines sonofgodprinciples: μονογενὴς Θεὸς: Here and throughout John’s Gospel, the phrase the One and Only is a title for Jesus that could refer to: (1) Jesus being unique as the only member of his kind. Alternate translation: [the Unique God]; or (2) Jesus being the only child of his Father. Alternate translation: [the Only Begotten God]
- [TN] figs explicit: μονογενὴς Θεὸς: Here, God indicates that Jesus, who is called the One and Only, is God. You could include this information if that would be helpful to your readers. Alternate translation: [the One and Only, who is God]
- [TN] figs idiom: ὁ ὢν εἰς τὸν κόλπον τοῦ Πατρὸς: Here, in the bosom of is an idiom that refers to having a close and intimate relationship with someone. If your readers would not understand this, you could use an equivalent idiom or use plain language. Alternate translation: [who has a close relationship with the Father]
- [TN] guidelines sonofgodprinciples: τοῦ Πατρὸς: Father is an important title for God.
- [TN] figs explicit: ἐξηγήσατο: John assumes that his readers will understand that the word translated as has made him known refers to making people know something by explaining or revealing it clearly. You could include this information if that would be helpful to your readers. Alternate translation: [has explained him] or [has fully revealed him]
- [TW] God (Θεὸν): In the Bible, the term “God” refers to the eternal being who created the universe out of nothing. God exists as Father, Son, and Holy Spirit. God’s personal name is “Yahweh.” God has always existed; he existed before anything else existed, and he will continue to exist forever. He is the only true God and has authority over everything in the universe. God is perfectly righteous, infinitely wise, holy, sinless, just, merciful, and loving.
- [TW] God the Father, heavenly Father, Father (Πατρὸς): The terms “God the Father” and “heavenly Father” refer to Yahweh, the one true God. Another term with the same meaning is “Father,” used most often when Jesus was referring to him. God exists as God the Father, God the Son, and God the Holy Spirit. Each one is fully God, and yet they are only one God. This is a mystery that mere humans cannot fully understand. God the Father sent God the Son (Jesus) into the world and he sends the Holy Spirit to his people. Anyone who believes in God the Son becomes a child of God the Father, and God the Holy Spirit comes to live in that person. This is another mystery that human beings cannot fully understand.
- [MACULA] who the pronouns refer to: MACULA participant referents: ἐκεῖνος (He) = θεὸς.

**(b) Checkpoints:** ADD-NOTHING, NIC-ONE-GOD, NIC-SON-IS-GOD, TRINITY, CHRIST-ALONE

**(d) en-general:** No one has ever seen God; the one and only God, who is at the Father's side, he has made [him] known.
- note: "At the Father's side" is literally "in the bosom of the Father", the place of closest friendship at a meal.
- for a human to decide: Variant: "the only God" (NA28, older manuscripts) or "the only Son" (TR, Byz).

**(d) ja-seeker:** いまだかつて神を見た者はいません。父のふところにおられるひとり子の神、このかたが［神を］明らかにされたのです。
- note: 「父のふところ」は、食事の席で隣にいる、いちばん親しい位置を表します。
- for a human to decide: Variant: 「ひとり子の神」 (NA28) or 「ひとり子」 (TR, Byz).

**(e) Human review:** pending

## Mark 1:1-15

### Mrk.1.1

**(a) Base text:** Ἀρχὴ τοῦ εὐαγγελίου Ἰησοῦ Χριστοῦ υἱοῦ τοῦ θεοῦ·


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| Ἀρχὴ | ἀρχή | G0746 | beginning | noun, nominative singular feminine |
| τοῦ | ὁ | G3588 | the/this/who | article, genitive singular neuter |
| εὐαγγελίου | εὐαγγέλιον | G2098 | gospel | noun, genitive singular neuter |
| Ἰησοῦ | Ἰησοῦς | G2424 | Jesus/Joshua | noun, genitive singular masculine, name of a person |
| Χριστοῦ | Χριστός | G5547 | Christ | noun, genitive singular masculine, title |
| υἱοῦ | υἱός | G5207 | son | noun, genitive singular masculine |
| τοῦ | ὁ | G3588 | the/this/who | article, genitive singular masculine |
| θεοῦ· | θεός | G2316 | God | noun, genitive singular masculine, title |

**(b) Context notes** (unreviewed):
- [TN] figs possession: τοῦ εὐαγγελίου Ἰησοῦ Χριστοῦ: Here, Mark is using the possessive form to describe a gospel that is about Jesus Christ. If this is not clear in your language, you could express the idea in another way. Alternate translation: [of the gospel concerning Jesus Christ]
- [TN] guidelines sonofgodprinciples: Υἱοῦ Θεοῦ: Son of God is an important title for Jesus that describes his relationship with God the Father.
- [TN] translate textvariants: Υἱοῦ Θεοῦ: Many ancient manuscripts include the phrase the Son of God. The ULT follows that reading. A few ancient manuscripts do not include these words. If a translation of the Bible exists in your region, you may wish to use the reading that it uses. If a translation of the Bible does not exist in your region, you may wish to use the reading of the ULT.
- [TW] good news, gospel (τοῦ εὐαγγελίου): The term “gospel” literally means “good news” and refers to a message or announcement that tells people something that benefits them and makes them glad. In the Bible, this term usually refers to the message about God’s salvation for people through Jesus’ sacrifice on the cross. In most English Bibles, “good news” is usually translated as “gospel” and is also used in phrases such as, the “gospel of Jesus Christ,” the “gospel of God” and the “gospel of the kingdom.”
- [TW] Jesus, Jesus Christ, Christ Jesus (Ἰησοῦ): Jesus is God’s Son. The name “Jesus” means “Yahweh saves.” The term “Christ” is a title that means “anointed one” and is another word for Messiah. The two names are often combined as “Jesus Christ” or “Christ Jesus.” These names emphasize that God’s Son is the Messiah, who came to save people from being punished eternally for their sins. In a miraculous way, the Holy Spirit caused the eternal Son of God to be born as a human being. His mother was told by an angel to call him “Jesus” because he was destined to save people from their sins. Jesus did many miracles that revealed that he is God and that he is the Christ, or the Messiah.
- [TW] Christ, Messiah (Χριστοῦ): The terms “Messiah” and “Christ” mean “Anointed One” and refer to Jesus, God’s Son. Both “Messiah” and “Christ” are used in the New Testament to refer to God’s Son, whom God the Father appointed to rule as king over his people, and to save them from sin and death. In the Old Testament, the prophets wrote prophecies about the Messiah hundreds of years before he came to earth. Often a word meaning “anointed (one)” is used in the Old Testament to refer to the Messiah who would come.
- [TW] Son of God, the Son (Υἱοῦ Θεοῦ): The term “Son of God” refers to Jesus, the Word of God, who came into the world as a human being. He is also often referred to as “the Son.” The Son of God has the same nature as God the Father, and is fully God. God the Father, God the Son, and God the Holy Spirit are all of one essence. Unlike human sons, the Son of God has always existed.

**(b) Checkpoints:** ADD-NOTHING, KEEP-HISTORY, NIC-ONE-GOD, NIC-SON-IS-GOD, MESSIAH-SON, GOSPEL-KINGDOM

**(d) en-general:** The beginning of the good news of Jesus Christ, the Son of God.
- note: "Good news" (euangelion, gospel) was a word for royal announcements.
- note: "Christ" is the title Messiah, the anointed King.
- for a human to decide: Variant: "Son of God" is missing in some early manuscripts (SBL, WH).

**(d) ja-seeker:** 神の子、イエス・キリストのよい知らせの始まり。
- note: 「よい知らせ」は「福音」とも訳されます。
- note: 「キリスト」は「メシア（油を注がれた王）」という称号です。
- for a human to decide: 「よい知らせ」 or 「福音」. Native Japanese reader to confirm naturalness.

**(e) Human review:** pending

### Mrk.1.2

**(a) Base text:** καθὼς γέγραπται ἐν τῷ Ἠσαΐᾳ τῷ προφήτῃ· ἐγὼ ἀποστέλλω τὸν ἄγγελόν μου πρὸ προσώπου σου, ὃς κατασκευάσει τὴν ὁδόν σου

- variant: καθὼς (base word; other reading: Ὡς (t=Hōs) As - G5613=PRT in: TR+Byz)
- variant: τῷ (base word; other reading: τοῖς (t=tois) in the - G3588=T-DPM in: TR+Byz)
- variant: προφήτῃ· (base word; other reading: προφήταις (T=prophētais) prophets - G4396=N-DPM in: TR+Byz)
- variant: ἰδοὺ (in NA27+Tyn+SBL+WH+Treg+TR+Byz)
- variant: ἔμπροσθέν (in TR+Byz)
- variant: σου. (in TR+Byz)

**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| καθὼς | καθώς | G2531 | as/just as | conjunction |
| γέγραπται | γράφω | G1125 | to write | verb, perfect passive indicative, third person singular |
| ἐν | ἐν | G1722 | in/on/among | preposition |
| τῷ | ὁ | G3588 | the/this/who | article, dative singular masculine |
| Ἠσαΐᾳ | Ἡσαΐας | G2268 | Isaiah | noun, dative singular masculine, name of a person |
| τῷ | ὁ | G3588 | the/this/who | article, dative singular masculine |
| προφήτῃ· | προφήτης | G4396 | prophet | noun, dative singular masculine |
| ἐγὼ | ἐγώ | G1473 | I/we | personal pronoun, first person nominative singular |
| ἀποστέλλω | ἀποστέλλω | G0649 | to send | verb, present active indicative, first person singular |
| τὸν | ὁ | G3588 | the/this/who | article, accusative singular masculine |
| ἄγγελόν | ἄγγελος | G0032 | angel | noun, accusative singular masculine |
| μου | ἐγώ | G3165 | I/we | personal pronoun, first person genitive singular |
| πρὸ | πρό | G4253 | before | preposition |
| προσώπου | πρόσωπον | G4383 | face | noun, genitive singular neuter |
| σου, | σύ | G4771 | you | personal pronoun, second person genitive singular |
| ὃς | ὅς, ἥ | G3739 | which | relative pronoun, nominative singular masculine |
| κατασκευάσει | κατασκευάζω | G2680 | to prepare | verb, future active indicative, third person singular |
| τὴν | ὁ | G3588 | the/this/who | article, accusative singular feminine |
| ὁδόν | ὁδός | G3598 | road | noun, accusative singular feminine |
| σου | σύ | G4771 | you | personal pronoun, second person genitive singular |

**(b) Context notes** (unreviewed):
- [TN] writing quotations: καθὼς γέγραπται ἐν τῷ Ἠσαΐᾳ τῷ προφήτῃ: In Mark’s culture, Just as it has been written is a normal way to introduce quotations from important texts, in this case, the Old Testament books written by the prophet Malachi and by Isaiah the prophet (see Malachi 3:1 and Isaiah 40:3). If it would be helpful in your language, you could use a comparable phrase that indicates that Mark is quoting from important texts. Alternate translation: [Just as you can read in what Isaiah the prophet wrote] or [Just as it says in the Scriptures connected with Isaiah the prophet]
- [TN] figs metonymy: ἐν τῷ Ἠσαΐᾳ τῷ προφήτῃ: Here, Isaiah the prophet represents the book written by Isaiah. If it would be helpful in your language, you could use an equivalent expression from your language or state the meaning plainly. Alternate translation: [in the scroll of Isaiah the prophet]
- [TN] figs idiom: πρὸ προσώπου σου: Here, the phrase before your face means before or in front of the person. If it would be helpful in your language, you could use a comparable phrase or state the meaning plainly. Alternate translation: [in front of you] or [before I send you]
- [TN] figs metaphor: κατασκευάσει τὴν ὁδόν σου: Here the author of the quotation speaks of helping people to get ready for the coming of the Messiah as if it were preparing the way or road for the Messiah. If it would be helpful in your language, you could use a comparable figure of speech or state the meaning plainly. Alternate translation: [will help people get ready for you to arrive]
- [TW] Isaiah (τῷ Ἠσαΐᾳ): Isaiah was a prophet of God who prophesied during the reigns of four kings of Judah: Uzziah, Jotham, Ahaz, and Hezekiah. He lived in Jerusalem during the time when the Assyrians were attacking the city, during the reign of Hezekiah. The Old Testament book of Isaiah is one of the major books of the Bible. Isaiah wrote many prophecies that came true while he was still living.
- [TW] prophet, prophecy, prophesy, seer, prophetess (προφήτῃ): A “prophet” is a man who speaks God’s messages to people. A woman who does this is called a “prophetess.” Often prophets warned people to turn away from their sins and obey God. A “prophecy” is the message that the prophet speaks. To “prophesy” means to speak God’s messages. Often the message of a prophecy was about something that would happen in the future.
- [TW] messenger (τὸν ἄγγελόν): The term “messenger” refers to someone who is given a message to tell others. In ancient times, a messenger would be sent from the battlefield to tell people back in the city what was happening. An angel is a special kind of messenger whom God sends to give people messages. Some translations translate “angel” as “messenger.” John the Baptist was called a messenger who came before Jesus to announce the Messiah’s coming and to prepare people to receive him.
- [MACULA] who the pronouns refer to: MACULA participant referents: σου (of You) = Ἰησοῦ (1:1); ὃς (who) = ἄγγελόν.

**(b) Checkpoints:** ADD-NOTHING, KEEP-HISTORY, NO-ANTI-JUDAISM

**(d) en-general:** As it is written in Isaiah the prophet: "I myself am sending my messenger ahead of you, who will prepare your way,"
- note: The quotation joins Mal 3:1 with Isa 40:3 (verse 3).
- for a human to decide: TAGNT edition tags for "idou" and "ego" in this verse look inconsistent (NA27 and NA28 normally agree in Mark).
- for a human to decide: Variant: TR and Byz read "in the prophets".

**(d) ja-seeker:** 預言者イザヤ［の書］に、こう書かれているとおりです。「わたしは、わたしの使いをあなたより先に遣わす。彼はあなたの道を整える。」
- note: この引用は、マラキ書3章1節とイザヤ書40章3節を合わせたものです。
- for a human to decide: TAGNT edition tags for "idou" need checking.

**(e) Human review:** pending

### Mrk.1.3

**(a) Base text:** φωνὴ βοῶντος ἐν τῇ ἐρήμῳ ἑτοιμάσατε τὴν ὁδὸν κυρίου, εὐθείας ποιεῖτε τὰς τρίβους αὐτοῦ.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| φωνὴ | φωνή | G5456 | voice/sound | noun, nominative singular feminine |
| βοῶντος | βοάω | G0994 | to cry out | verb, present active participle, genitive singular masculine |
| ἐν | ἐν | G1722 | in/on/among | preposition |
| τῇ | ὁ | G3588 | the/this/who | article, dative singular feminine |
| ἐρήμῳ | ἔρημος | G2048 | deserted | adjective, dative singular feminine |
| ἑτοιμάσατε | ἑτοιμάζω | G2090 | to make ready | verb, aorist active imperative, second person plural |
| τὴν | ὁ | G3588 | the/this/who | article, accusative singular feminine |
| ὁδὸν | ὁδός | G3598 | road | noun, accusative singular feminine |
| κυρίου, | κύριος | G2962 | lord | noun, genitive singular masculine, title |
| εὐθείας | εὐθύς | G2117 | straight/upright | adjective, accusative plural feminine |
| ποιεῖτε | ποιέω | G4160 | to do/make | verb, present active imperative, second person plural |
| τὰς | ὁ | G3588 | the/this/who | article, accusative plural feminine |
| τρίβους | τρίβος | G5147 | path | noun, accusative plural feminine |
| αὐτοῦ.¶ | αὐτός | G0846 | he/she/it/self | personal pronoun, genitive singular masculine |

**(b) Context notes** (unreviewed):
- [TN] figs synecdoche: φωνὴ βοῶντος: The author of the quotation is using voice to represent a person speaking. If it would be helpful in your language, you could use an equivalent expression from your culture or state the meaning plainly. Alternate translation: [a person calling out] or [someone calling out]
- [TN] figs parallelism: ἑτοιμάσατε τὴν ὁδὸν Κυρίου, εὐθείας ποιεῖτε τὰς τρίβους αὐτοῦ: These two phrases mean basically the same thing. The second emphasizes the meaning of the first by repeating the same idea with different words. Hebrew poetry was based on this kind of repetition, and it would be good to show this to your readers by including both phrases in your translation rather than combining them. However, if it would be helpful to your readers, you could connect the phrases with a connecting word in order to show that the second phrase is repeating the first one, not saying something additional. Alternate translation: [Make ready the way of the Lord, yes, make his paths straight]
- [TN] figs metaphor: ἑτοιμάσατε τὴν ὁδὸν Κυρίου, εὐθείας ποιεῖτε τὰς τρίβους αὐτοῦ: Here the author of the quotation speaks as if people should build or maintain roads for the Lord to travel on as he comes to visit his people. He means that people need to be living and acting in proper ways when the Lord appears to his people. If it would be helpful in your language, you could express the metaphor in simile form or state the meaning plainly. Alternate translation: [Live and behave in a way that pleases God, as if you were making a road ready for him to travel on]
- [TW] call, called, call out, called out (βοῶντος): The terms “call” and “call out,” in this sense, mean to speak loudly. To “call out” to someone means to shout, to announce, or to proclaim. It can also mean to ask someone for help, especially God. In some contexts the terms “call” and “call out” mean to loudly ask for help.
- [TW] desert, wilderness (ἐρήμῳ): A desert, or wilderness, is a dry, barren place where very few plants and trees can grow. A desert is a land area with a dry climate and few plants or animals. Because of the harsh conditions, very few people can live in the desert, so it is also referred to as “wilderness.” “Wilderness” conveys the meaning of being remote, desolate and isolated from people.
- [TW] lord, Lord, master, sir (Κυρίου): In the Bible, the term “lord” generally refers to someone who has ownership or authority over other people. In the Bible, however, the term is used to address many different kinds of people, including God. This word is sometimes translated as “master” when addressing Jesus or when referring to someone who owns slaves. Some English versions translate this as “sir” in contexts where someone is politely addressing someone of higher status. In the Old Testament, this term is also used in expressions such as “Lord God Almighty” or “Lord Yahweh” or “Yahweh our Lord.”
- [MACULA] syntax: predicate (φωνὴ βοῶντος ἐν τῇ ἐρήμῳ Ἑτοιμάσατε τὴν ὁδὸν κυρίου εὐθείας ποιεῖτε τὰς τρίβους αὐτοῦ): MACULA marks "φωνὴ βοῶντος ἐν τῇ ἐρήμῳ Ἑτοιμάσατε τὴν ὁδὸν κυρίου εὐθείας ποιεῖτε τὰς τρίβους αὐτοῦ" (The voice of one crying in the wilderness Prepare the way of the Lord straight make the paths of Him) as the predicate; the subject is not written as a separate word.
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτοῦ (of Him) = κυρίου.

**(b) Checkpoints:** ADD-NOTHING

**(d) en-general:** the voice of one crying out in the wilderness: "Prepare the way of the Lord, make his paths straight."
- note: From Isa 40:3, where the prophet announces God's own coming.

**(d) ja-seeker:** 荒野で叫ぶ者の声がする。「主の道を用意せよ。その道筋をまっすぐにせよ。」
- note: イザヤ書40章3節の言葉で、神ご自身が来られることを告げています。

**(e) Human review:** pending

### Mrk.1.4

**(a) Base text:** Ἐγένετο Ἰωάννης βαπτίζων ἐν τῇ ἐρήμῳ καὶ κηρύσσων βάπτισμα μετανοίας εἰς ἄφεσιν ἁμαρτιῶν.

- variant: ὁ (in NA27+Tyn+SBL+WH+Treg)

**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| Ἐγένετο | γίνομαι | G1096 | to be | verb, aorist middle deponent indicative, third person singular |
| Ἰωάννης | Ἰωάννης | G2491 | John | noun, nominative singular masculine, name of a person |
| βαπτίζων | βαπτίζω | G0907 | to baptize | verb, present active participle, nominative singular masculine |
| ἐν | ἐν | G1722 | in/on/among | preposition |
| τῇ | ὁ | G3588 | the/this/who | article, dative singular feminine |
| ἐρήμῳ | ἔρημος | G2048 | deserted | adjective, dative singular feminine |
| καὶ | καί | G2532 | and | conjunction |
| κηρύσσων | κηρύσσω | G2784 | to preach | verb, present active participle, nominative singular masculine |
| βάπτισμα | βάπτισμα | G0908 | baptism | noun, accusative singular neuter |
| μετανοίας | μετάνοια | G3341 | repentance | noun, genitive singular feminine |
| εἰς | εἰς | G1519 | toward | preposition |
| ἄφεσιν | ἄφεσις | G0859 | forgiveness | noun, accusative singular feminine |
| ἁμαρτιῶν. | ἁμαρτία | G0266 | sin | noun, genitive plural feminine |

**(b) Context notes** (unreviewed):
- [TN] figs explicit: ἐγένετο Ἰωάννης, ὁ βαπτίζων ἐν τῇ ἐρήμῳ, καὶ κηρύσσων: Here, the phrase translated as the one baptizing could be: (1) a description of what John did, in parallel with the word preaching. Alternate translation: [John came. He was baptizing in the wilderness and preaching]; or (2) a title (“the Baptist”) that people called John. Alternate translation: [John the Baptist came in the wilderness, preaching]
- [TN] figs explicit: κηρύσσων βάπτισμα μετανοίας: Here Mark implies that John was preaching that people should undergo a baptism of repentance. If it would be helpful in your language, you could make that idea more explicit. Alternate translation: [preaching that people should receive a baptism of repentance] or [preaching that people should ask to receive a baptism of repentance]
- [TN] figs possession: βάπτισμα μετανοίας: Here, Mark is using the possessive form to describe a baptism that shows or expresses repentance. If this is not clear in your language, you could express the idea in another way. Alternate translation: [a baptism that expresses repentance] or [a baptism that demonstrates repentance]
- [TN] grammar connect logic goal: εἰς ἄφεσιν ἁμαρτιῶν: Here, the phrase for the forgiveness of sins indicates the goal of the baptism of repentance. If it would be helpful in your language, you could use a different word or phrase that indicates the goal of an action. Alternate translation: [that would lead to forgiveness of sins]
- [TW] John (the Baptist) (Ἰωάννης): John was the son of Zechariah and Elizabeth. Since “John” was a common name, he is often called “John the Baptist” to distinguish him from the other people named John, such as the Apostle John. John was the prophet whom God sent to prepare people to believe in and follow the Messiah. John told people to confess their sins, turn to God, and stop sinning, so that they would be ready to receive the Messiah. John baptized many people in water as a sign that they were sorry for their sins and were turning away from them.
- [TW] baptize, baptized, baptism (βαπτίζων): In the New Testament, the terms “baptize” and “baptism” usually refer to ritually bathing a Christian with water to show that he has been cleansed from sin and has been united with Christ.
- [TW] desert, wilderness (ἐρήμῳ): A desert, or wilderness, is a dry, barren place where very few plants and trees can grow. A desert is a land area with a dry climate and few plants or animals. Because of the harsh conditions, very few people can live in the desert, so it is also referred to as “wilderness.” “Wilderness” conveys the meaning of being remote, desolate and isolated from people.
- [TW] preach, preaching, preacher, proclaim, proclamation (κηρύσσων): To “preach” means to speak to a group of people, teaching them about God and urging them to obey him. To “proclaim” means to announce or declare something publicly and boldly. Often preaching is done by one person to a large group of people. It is usually spoken, not written. “Preaching” and “teaching” are similar, but are not exactly the same. “Preaching” mainly refers to publicly proclaiming spiritual or moral truth, and urging the audience to respond. “Teaching” is a term that emphasizes instruction, that is, giving people information or teaching them how to do something.
- [TW] repent, repentance (μετανοίας): The terms “repent” and “repentance” refer to turning away from sin and turning back to God. To “repent” literally means to “change one’s mind.” In the Bible, “repent” usually means to turn away from a sinful, human way of thinking and acting, and to turn to God’s way of thinking and acting. When people truly repent of their sins, God forgives them and helps them start obeying him.
- [TW] forgive, forgiven, forgiveness, pardon, pardoned (ἄφεσιν): To forgive someone means to not hold a grudge against that person even though they did something hurtful. “Forgiveness” is the act of forgiving someone. Forgiving someone often means not punishing that person for something he has done wrong. This term can be used figuratively to mean “cancel,” as in the expression “forgive a debt.” When people confess their sins, God forgives them based on Jesus’ sacrificial death on the cross.
- [TW] sin, sinful, sinner, sinning (ἁμαρτιῶν): The term “sin” refers to actions, thoughts, and words that are against God’s will and laws. Sin can also refer to not doing something that God wants us to do. Sin includes anything we do that does not obey or please God, even things that other people do not know about. Thoughts and actions that disobey God’s will are called “sinful.” Because Adam sinned, all human beings are born with a “sinful nature,” a nature that that controls them and causes them to sin.

**(b) Checkpoints:** ADD-NOTHING, KEEP-HISTORY, CROSS-SIN-REPENT

**(d) en-general:** John came, baptizing in the wilderness and proclaiming a baptism of repentance for the forgiveness of sins.
- note: To repent is to turn the whole life back to God.
- note: Baptism was a washing in water.
- for a human to decide: Variant: some editions read "John the Baptizer".

**(d) ja-seeker:** ヨハネが荒野に現れ、洗礼を授け、罪の赦しを得させる悔い改めの洗礼を宣べ伝えていました。
- note: 「悔い改め」は、後悔するだけでなく、生き方全体を神に向け直すことです。
- note: 「洗礼」は水に浸す儀式です。

**(e) Human review:** pending

### Mrk.1.5

**(a) Base text:** καὶ ἐξεπορεύετο πρὸς αὐτὸν πᾶσα ἡ Ἰουδαία χώρα καὶ οἱ Ἱεροσολυμῖται πάντες, καὶ ἐβαπτίζοντο ὑπ᾽ αὐτοῦ ἐν τῷ Ἰορδάνῃ ποταμῷ ἐξομολογούμενοι τὰς ἁμαρτίας αὐτῶν.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| καὶ | καί | G2532 | and | conjunction |
| ἐξεπορεύετο | ἐκπορεύω | G1607 | to depart | verb, imperfect middle or passive deponent indicative, third person singular |
| πρὸς | πρός | G4314 | to/with | preposition |
| αὐτὸν | αὐτός | G0846 | he/she/it/self | personal pronoun, accusative singular masculine |
| πᾶσα | πᾶς | G3956 | all | adjective, nominative singular feminine |
| ἡ | ὁ | G3588 | the/this/who | article, nominative singular feminine |
| Ἰουδαία | Ἰουδαία | G2449 | Judea | noun, nominative singular feminine, name of a place |
| χώρα | χώρα | G5561 | country | noun, nominative singular feminine |
| καὶ | καί | G2532 | and | conjunction |
| οἱ | ὁ | G3588 | the/this/who | article, nominative plural masculine |
| Ἱεροσολυμῖται | Ἱεροσολυμίτης | G2415 | of Jerusalem | noun, nominative plural masculine, name of a place |
| πάντες, | πᾶς | G3956 | all | adjective, nominative plural masculine |
| καὶ | καί | G2532 | and | conjunction |
| ἐβαπτίζοντο | βαπτίζω | G0907 | to baptize | verb, imperfect passive indicative, third person plural |
| ὑπ᾽ | ὑπό | G5259 | by/under | preposition |
| αὐτοῦ | αὐτός | G0846 | he/she/it/self | personal pronoun, genitive singular masculine |
| ἐν | ἐν | G1722 | in/on/among | preposition |
| τῷ | ὁ | G3588 | the/this/who | article, dative singular masculine |
| Ἰορδάνῃ | Ἰορδάνης | G2446 | Jordan | noun, dative singular masculine, name of a place |
| ποταμῷ | ποταμός | G4215 | river | noun, dative singular masculine |
| ἐξομολογούμενοι | ἐξομολογέομαι | G1843 | to agree | verb, present middle participle, nominative plural masculine |
| τὰς | ὁ | G3588 | the/this/who | article, accusative plural feminine |
| ἁμαρτίας | ἁμαρτία | G0266 | sin | noun, accusative plural feminine |
| αὐτῶν. | αὐτός | G0846 | he/she/it/self | personal pronoun, genitive plural masculine |

**(b) Context notes** (unreviewed):
- [TN] figs hyperbole: πᾶσα ἡ Ἰουδαία χώρα καὶ οἱ Ἱεροσολυμεῖται πάντες: Mark twice writes all as a generalization for emphasis. If it would be helpful in your language, you could use a different way to express the emphasis. Alternate translation: [most of the Judea region and most of the Jerusalemites]
- [TN] figs synecdoche: πᾶσα ἡ Ἰουδαία χώρα: Here, the phrase all the Judea region represents the people who live in that area. If it would be helpful in your language, you could use an equivalent expression from your language or state the meaning plainly. Alternate translation: [all the inhabitants of the Judea region]
- [TN] figs explicit: ἐξομολογούμενοι: Here it is the people who are confessing, not John. If it would be helpful in your language, you could make that idea more explicit. Alternate translation: [as they confessed]
- [TW] Judea, Judah (Ἰουδαία): The term “Judea” refers to an area of land in ancient Israel. It is sometimes used in a narrow sense and other times in a broad sense. Sometimes “Judea” is used in a narrow sense to refer only to the province located in the southern part of ancient Israel just west of the Dead Sea. Some translations call this province “Judah.” Other times “Judea” has a broad sense and refers to all the provinces of ancient Israel, including Galilee, Samaria, Perea, Idumea and Judea (Judah). If translators want to make the distinction clear, the broad sense of Judea could be translated as “Judea Country” and the narrow sense could be translated as “Judea Province,” or “Judah Province” since this is the part of ancient Israel where the tribe of Judah had originally lived.
- [TW] Jerusalem (Ἱεροσολυμεῖται): Jerusalem was originally an ancient Canaanite city that later became the most important city in Israel. It is located about 34 kilometers west of the Salt Sea and just north of Bethlehem. It is still the capital city of Israel today. The name “Jerusalem” is first mentioned in the book of Joshua. Other Old Testament names for this city include “Salem” “city of Jebus,” and “Zion.” Both “Jerusalem” and “Salem,” have the root meaning of “peace.” Jerusalem was originally a Jebusite fortress called “Zion” which King David captured and made into his capital city. It was in Jerusalem that David’s son Solomon built the first temple in Jerusalem, on Mount Moriah, which was the mountain where Abraham had offered his son Isaac to God. The temple was rebuilt there after it was destroyed by the Babylonians.
- [TW] baptize, baptized, baptism (ἐβαπτίζοντο): In the New Testament, the terms “baptize” and “baptism” usually refer to ritually bathing a Christian with water to show that he has been cleansed from sin and has been united with Christ.
- [TW] Jordan River, Jordan (Ἰορδάνῃ): The Jordan River is a river that flows from north to south, and forms the eastern boundary of the land that was called Canaan. Today, the Jordan River separates Israel on its west from Jordan on its east. The Jordan River flows through the Sea of Galilee and then empties into the Dead Sea. When Joshua led the Israelites into Canaan, they had to cross the Jordan River. It was too deep to cross normally, but God miraculously stopped the river from flowing so they could walk across the river bed.
- [TW] confess, confession (ἐξομολογούμενοι): To confess means to admit or assert that something is true. A “confession” is a statement or admission that something is true. The term “confess” can refer to boldly stating the truth about God. It can also refer to admitting that we have sinned. The Bible says that if people confess their sins to God, he will forgive them. James the apostle wrote in his letter that when believers confess their sins to each other, this brings spiritual healing.
- [TW] sin, sinful, sinner, sinning (τὰς ἁμαρτίας): The term “sin” refers to actions, thoughts, and words that are against God’s will and laws. Sin can also refer to not doing something that God wants us to do. Sin includes anything we do that does not obey or please God, even things that other people do not know about. Thoughts and actions that disobey God’s will are called “sinful.” Because Adam sinned, all human beings are born with a “sinful nature,” a nature that that controls them and causes them to sin.
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτὸν (him) = Ἰωάννης (1:4); αὐτοῦ (him) = Ἰωάννης (1:4); αὐτῶν (of them) = χώρα and Ἱεροσολυμῖται.

**(b) Checkpoints:** ADD-NOTHING, KEEP-HISTORY, CROSS-SIN-REPENT

**(d) en-general:** And the whole region of Judea and all the people of Jerusalem were going out to him, and they were being baptized by him in the Jordan River, confessing their sins.

**(d) ja-seeker:** ユダヤ地方の全域とエルサレムの人々がみな、ヨハネのもとに出て行き、自分の罪を告白して、ヨルダン川で彼から洗礼を受けていました。

**(e) Human review:** pending

### Mrk.1.6

**(a) Base text:** καὶ ἦν ὁ Ἰωάννης ἐνδεδυμένος τρίχας καμήλου καὶ ζώνην δερματίνην περὶ τὴν ὀσφὺν αὐτοῦ καὶ ἐσθίων ἀκρίδας καὶ μέλι ἄγριον.

- variant: δὲ (in TR+Byz)

**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| καὶ | καί | G2532 | and | conjunction |
| ἦν | εἰμί | G1510 | to be | verb, imperfect active indicative, third person singular |
| ὁ | ὁ | G3588 | the/this/who | article, nominative singular masculine |
| Ἰωάννης | Ἰωάννης | G2491 | John | noun, nominative singular masculine, name of a person |
| ἐνδεδυμένος | ἐνδύω | G1746 | to put on | verb, perfect middle participle, nominative singular masculine |
| τρίχας | θρίξ | G2359 | hair | noun, accusative plural feminine |
| καμήλου | κάμηλος | G2574 | camel | noun, genitive singular feminine |
| καὶ | καί | G2532 | and | conjunction |
| ζώνην | ζώνη | G2223 | belt/sash/girdle | noun, accusative singular feminine |
| δερματίνην | δερμάτινος | G1193 | made of leather | adjective, accusative singular feminine |
| περὶ | περί | G4012 | about | preposition |
| τὴν | ὁ | G3588 | the/this/who | article, accusative singular feminine |
| ὀσφὺν | ὀσφῦς | G3751 | loins | noun, accusative singular feminine |
| αὐτοῦ | αὐτός | G0846 | he/she/it/self | personal pronoun, genitive singular masculine |
| καὶ | καί | G2532 | and | conjunction |
| ἐσθίων | ἐσθίω | G2068 | to eat | verb, present active participle, nominative singular masculine |
| ἀκρίδας | ἀκρίς | G0200 | locust | noun, accusative plural feminine |
| καὶ | καί | G2532 | and | conjunction |
| μέλι | μέλι | G3192 | honey | noun, accusative singular neuter |
| ἄγριον. | ἄγριος | G0066 | wild | adjective, accusative singular neuter |

**(b) Context notes** (unreviewed):
- [TN] writing background: καὶ ... ὁ Ἰωάννης: Here Mark uses the word And to introduce background information that will help readers understand what happens next. The word does not introduce another event in the story. This background information is found in 1:6-8. Use a natural form in your language for introducing background information. Alternate translation: [Concerning this John, he]
- [TN] figs explicit: ἦν ... ἐνδεδυμένος τρίχας καμήλου: Here Mark implies that John wore clothes made from camel hair. If it would be helpful in your language, you could use an equivalent expression or plain language. Alternate translation: [wore clothing made from the hair of camels]
- [TN] translate unknown: ζώνην δερματίνην: A leather belt is a thin strap made from animal skin that holds clothing in place. If your readers would not be familiar with this type of clothing, you could use the name of something similar in your area or you could use a more general term. Alternate translation: [an animal skin strap] or [a band made from animal skin]
- [TW] John (the Baptist) (ὁ Ἰωάννης): John was the son of Zechariah and Elizabeth. Since “John” was a common name, he is often called “John the Baptist” to distinguish him from the other people named John, such as the Apostle John. John was the prophet whom God sent to prepare people to believe in and follow the Messiah. John told people to confess their sins, turn to God, and stop sinning, so that they would be ready to receive the Messiah. John baptized many people in water as a sign that they were sorry for their sins and were turning away from them.
- [TW] camel (καμήλου): A camel is a large, four legged animal with one or two humps on its back. (See also: How to Translate Unknowns) In Bible times, the camel was the largest animal found in Israel and the surrounding regions. The camel was used mainly for carrying people and burdens. Some people groups also used camels for food but not the Israelites because God said that camels were unclean and were not to be eaten.
- [TW] loins (τὴν ὀσφὺν): The term “loins” refers to the part of the body of an animal or person that is between the lower ribs and the hip bones, also known as the lower abdomen. The expression “gird up the loins” refers to preparing to work hard. It comes from the custom of tucking the bottom of one’s robe into a belt around the waist in order to move with ease. The term “loins” is often used in the Bible to refer to the lower back part of an animal that was sacrificed. In the Bible, the term “loins” often refers figuratively and euphemistically to a man’s reproductive organs as the source of his descendants. (See: euphemism)
- [TW] locust (ἀκρίδας): The term “locust” refers to a type of large, flying grasshopper that sometimes flies with many other of its kind in a very destructive swarm that eats all vegetation. Locusts and other grasshoppers are large, straight-winged insects with long, jointed back legs that give them the ability to jump a long distance way. In the Old Testament, swarming locusts were referred to figuratively as a symbol or picture of the overwhelming devastation that would come as a result of Israel’s disobedience. God sent locusts as one of the ten plagues against the Egyptians.
- [TW] honey, honeycomb (μέλι): “Honey” is the sweet, sticky, edible substance that honeybees make out of flower nectar. Honeycomb is the waxy frame where the bees store honey. Depending on the kind, honey can be yellowish or brownish in color. Honey can be found in the wild, such as in the hollow of a tree, or wherever bees make a nest. People also raise bees in hives in order to produce honey to eat or sell, but probably the honey mentioned in the Bible was wild honey. Three people that the Bible specifically mentions as eating wild honey were Jonathan, Samson, and John the Baptist.
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτοῦ (of him) = Ἰωάννης.
- [OSS note, not sourced] John's clothing: A camel-hair garment and leather belt is how the prophet Elijah is described (2 Kgs 1:8); Malachi promised Elijah would come before the day of the LORD (Mal 4:5). Locusts are among the insects the Law allows as food (Lev 11:22).

**(b) Checkpoints:** ADD-NOTHING, KEEP-HISTORY

**(d) en-general:** John was clothed in camel's hair, with a leather belt around his waist, and he ate locusts and wild honey.
- note: This is how the prophet Elijah dressed (2 Kgs 1:8).

**(d) ja-seeker:** ヨハネはらくだの毛をまとい、腰に革の帯を締め、いなごと野蜜を食べていました。
- note: これは預言者エリヤと同じ姿です（列王記第二1章8節）。

**(e) Human review:** pending

### Mrk.1.7

**(a) Base text:** καὶ ἐκήρυσσεν λέγων· ἔρχεται ὁ ἰσχυρότερός μου ὀπίσω μου, οὗ οὐκ εἰμὶ ἱκανὸς κύψας λῦσαι τὸν ἱμάντα τῶν ὑποδημάτων αὐτοῦ.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| καὶ | καί | G2532 | and | conjunction |
| ἐκήρυσσεν | κηρύσσω | G2784 | to preach | verb, imperfect active indicative, third person singular |
| λέγων· | λέγω | G3004 | to speak | verb, present active participle, nominative singular masculine |
| ἔρχεται | ἔρχομαι | G2064 | to come/go | verb, present middle or passive deponent indicative, third person singular |
| ὁ | ὁ | G3588 | the/this/who | article, nominative singular masculine |
| ἰσχυρότερός | ἰσχυρός | G2478 | strong | adjective, nominative singular masculine, comparative |
| μου | ἐγώ | G3165 | I/we | personal pronoun, first person genitive singular |
| ὀπίσω | ὀπίσω | G3694 | after | preposition |
| μου, | ἐγώ | G3165 | I/we | personal pronoun, first person genitive singular |
| οὗ | ὅς, ἥ | G3739 | which | relative pronoun, genitive singular masculine |
| οὐκ | οὐ | G3756 | no | particle, negative |
| εἰμὶ | εἰμί | G1510 | to be | verb, present active indicative, first person singular |
| ἱκανὸς | ἱκανός | G2425 | sufficient | adjective, nominative singular masculine |
| κύψας | κύπτω | G2955 | to stoop/bend down | verb, aorist active participle, nominative singular masculine |
| λῦσαι | λύω | G3089 | to loose | verb, aorist active infinitive |
| τὸν | ὁ | G3588 | the/this/who | article, accusative singular masculine |
| ἱμάντα | ἱμάς | G2438 | leather strap | noun, accusative singular masculine |
| τῶν | ὁ | G3588 | the/this/who | article, genitive plural neuter |
| ὑποδημάτων | ὑπόδημα | G5266 | sandal | noun, genitive plural neuter |
| αὐτοῦ. | αὐτός | G0846 | he/she/it/self | personal pronoun, genitive singular masculine |

**(b) Context notes** (unreviewed):
- [TN] figs metaphor: ἔρχεται ... ὀπίσω μου: Here John speaks as if someone is walking behind him. He means that soon someone will continue what he has started doing. If it would be helpful in your language, you could state the meaning plainly. Alternate translation: [will preach after I have preached]
- [TN] figs explicit: οὐκ εἰμὶ ἱκανὸς, κύψας λῦσαι τὸν ἱμάντα τῶν ὑποδημάτων αὐτοῦ: Here, to untie the strap of someone’s sandals was a duty of a slave. John means that he is not worthy to be a slave to this person who is coming after him. If it would be helpful to your readers, you could make that idea more explicit. Alternate translation: [I am not worthy to be the slave who, stooping down, unties the strap of his sandals] or [I am not worthy to act as his slave]
- [TN] translate unknown: λῦσαι τὸν ἱμάντα τῶν ὑποδημάτων αὐτοῦ: In Jesus’ culture, people wore sandals on their feet by tying them on with a strap. To take off the sandals, someone had to untie the strap. If it would be helpful in your language, you could state more explicitly what it means to untie the strap, or you could use a more general term. Alternate translation: [to help him remove his sandals by untying the strap] or [to remove his sandals]
- [TW] preach, preaching, preacher, proclaim, proclamation (ἐκήρυσσεν): To “preach” means to speak to a group of people, teaching them about God and urging them to obey him. To “proclaim” means to announce or declare something publicly and boldly. Often preaching is done by one person to a large group of people. It is usually spoken, not written. “Preaching” and “teaching” are similar, but are not exactly the same. “Preaching” mainly refers to publicly proclaiming spiritual or moral truth, and urging the audience to respond. “Teaching” is a term that emphasizes instruction, that is, giving people information or teaching them how to do something.
- [TW] might, mighty, mighty works (ἰσχυρότερός): The terms “mighty” and “might” refer to having great strength or power. Often the word “might” is another word for “strength.” When talking about God, it can mean “power.” The phrase “mighty men” often refers to men who are courageous and victorious in battle. David’s band of faithful men who helped protect and defend him were often called “mighty men.” God is also referred to as the “mighty one.”
- [TW] sandal (τῶν ὑποδημάτων): A sandal is a simple shoe with a flat sole that is held onto the foot by straps that go around the foot or ankle. Sandals are worn by both men and women. In ancient Israel, a sandal was sometimes used to confirm a legal transaction, such as the selling of property. One person would take off a sandal and give it to the other person to show that the transaction was legal and binding. John said that he was not worthy to even untie Jesus’ sandals, which was a normal task for the servant or slave with the lowest status in a Jewish household.
- [MACULA] syntax: predicate (ἱκανὸς): MACULA marks "ἱκανὸς" (sufficient) as the predicate; the subject is not written as a separate word.
- [MACULA] who the pronouns refer to: MACULA participant referents: μου (than I) = Ἰωάννης (1:6); μου (me) = Ἰωάννης (1:6); οὗ (of whom) = ἰσχυρότερός; αὐτοῦ (of Him) = ἰσχυρότερός.

**(b) Checkpoints:** ADD-NOTHING

**(d) en-general:** And he proclaimed, saying, "After me comes one who is stronger than I am. I am not worthy to stoop down and untie the strap of his sandals.
- note: Untying sandals was a slave's task.
- for a human to decide: hikanos: "worthy" or "fit".

**(d) ja-seeker:** 彼はこう宣べ伝えていました。「わたしより力のあるかたが、わたしの後から来られます。わたしは、かがんでそのかたの履物のひもをほどく値打ちもありません。
- note: 履物のひもをほどくのは、奴隷の仕事でした。

**(e) Human review:** pending

### Mrk.1.8

**(a) Base text:** ἐγὼ ἐβάπτισα ὑμᾶς ὕδατι, αὐτὸς δὲ βαπτίσει ὑμᾶς ἐν πνεύματι ἁγίῳ.

- variant: μὲν (in TR+Byz)
- variant: ἐν (in Tyn+Treg+TR+Byz)

**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| ἐγὼ | ἐγώ | G1473 | I/we | personal pronoun, first person nominative singular |
| ἐβάπτισα | βαπτίζω | G0907 | to baptize | verb, aorist active indicative, first person singular |
| ὑμᾶς | σύ | G4771 | you | personal pronoun, second person accusative plural |
| ὕδατι, | ὕδωρ, ὕδατος | G5204 | water | noun, dative singular neuter |
| αὐτὸς | αὐτός | G0846 | he/she/it/self | personal pronoun, nominative singular masculine |
| δὲ | δέ | G1161 | but/and | conjunction |
| βαπτίσει | βαπτίζω | G0907 | to baptize | verb, future active indicative, third person singular |
| ὑμᾶς | σύ | G4771 | you | personal pronoun, second person accusative plural |
| ἐν | ἐν | G1722 | in/on/among | preposition |
| πνεύματι | πνεῦμα | G4151 | spirit/breath | noun, dative singular neuter |
| ἁγίῳ.¶ | ἅγιος | G0040 | holy | adjective, dative singular neuter |

**(b) Context notes** (unreviewed):
- [TN] figs metaphor: αὐτὸς δὲ βαπτίσει ὑμᾶς ἐν Πνεύματι Ἁγίῳ: Here John indicates that the one coming after him will cause people to experience the Holy Spirit, just as John caused people to experience water in baptism. If possible, preserve the baptism metaphor or express the idea in simile form. Alternate translation: [but he will baptize you, as it were, with the Holy Spirit] or [and he also will perform something like baptism, but he will use the Holy Spirit]
- [TN] grammar connect logic contrast: δὲ: Here, the word but introduces what the one coming after John will use for baptism in contrast to what John uses. If it would be helpful in your language, you could use a different word or phrase that introduces a contrast. Alternate translation: [and, in contrast,]
- [TW] baptize, baptized, baptism (ἐβάπτισα): In the New Testament, the terms “baptize” and “baptism” usually refer to ritually bathing a Christian with water to show that he has been cleansed from sin and has been united with Christ.
- [TW] Holy Spirit, Spirit of God, Spirit of the Lord, Spirit (Πνεύματι Ἁγίῳ): These terms all refer to the Holy Spirit, who is God. The one true God exists eternally as the Father, the Son, and the Holy Spirit. The Holy Spirit is also referred to as “the Spirit” and “Spirit of Yahweh” and “Spirit of truth.” Because the Holy Spirit is God, he is absolutely holy, infinitely pure, and morally perfect in all his nature and in everything he does. Along with the Father and the Son, the Holy Spirit was active in creating the world.
- [MACULA] who the pronouns refer to: MACULA participant referents: ἐγὼ (I) = Ἰωάννης (1:6); ὑμᾶς (you) = χώρα (1:5) and Ἱεροσολυμῖται (1:5); αὐτὸς (He) = ἰσχυρότερός (1:7).

**(b) Checkpoints:** ADD-NOTHING, TRINITY

**(d) en-general:** I baptized you with water, but he will baptize you with the Holy Spirit."

**(d) ja-seeker:** わたしはあなたがたに水で洗礼を授けましたが、このかたは聖霊によって洗礼をお授けになります。」
- note: 「聖霊」は神ご自身の霊です。

**(e) Human review:** pending

### Mrk.1.9

**(a) Base text:** Καὶ ἐγένετο ἐν ἐκείναις ταῖς ἡμέραις ἦλθεν Ἰησοῦς ἀπὸ Ναζαρὲτ τῆς Γαλιλαίας καὶ ἐβαπτίσθη εἰς τὸν Ἰορδάνην ὑπὸ Ἰωάννου.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| Καὶ | καί | G2532 | and | conjunction |
| ἐγένετο | γίνομαι | G1096 | to be | verb, aorist middle deponent indicative, third person singular |
| ἐν | ἐν | G1722 | in/on/among | preposition |
| ἐκείναις | ἐκεῖνος | G1565 | that | demonstrative pronoun, dative plural feminine |
| ταῖς | ὁ | G3588 | the/this/who | article, dative plural feminine |
| ἡμέραις | ἡμέρα | G2250 | day | noun, dative plural feminine |
| ἦλθεν | ἔρχομαι | G2064 | to come/go | verb, aorist active indicative, third person singular |
| Ἰησοῦς | Ἰησοῦς | G2424 | Jesus/Joshua | noun, nominative singular masculine, name of a person |
| ἀπὸ | ἀπό | G0575 | away from | preposition |
| Ναζαρὲτ | Ναζαρέθ, Ναζαρά | G3478 | Nazareth | noun, genitive singular feminine, name of a place |
| τῆς | ὁ | G3588 | the/this/who | article, genitive singular feminine |
| Γαλιλαίας | Γαλιλαία | G1056 | Galilee | noun, genitive singular feminine, name of a place |
| καὶ | καί | G2532 | and | conjunction |
| ἐβαπτίσθη | βαπτίζω | G0907 | to baptize | verb, aorist passive indicative, third person singular |
| εἰς | εἰς | G1519 | toward | preposition |
| τὸν | ὁ | G3588 | the/this/who | article, accusative singular masculine |
| Ἰορδάνην | Ἰορδάνης | G2446 | Jordan | noun, accusative singular masculine, name of a place |
| ὑπὸ | ὑπό | G5259 | by/under | preposition |
| Ἰωάννου. | Ἰωάννης | G2491 | John | noun, genitive singular masculine, name of a person |

**(b) Context notes** (unreviewed):
- [TN] figs idiom: ἐν ἐκείναις ταῖς ἡμέραις: Here, Mark uses the term days to refer to a particular period of time. If it would be helpful in your language, you could use a different word or phrase that identifies a particular period of time. Alternate translation: [during that time]
- [TN] figs explicit: ἐν ἐκείναις ταῖς ἡμέραις: The phrase those days refers to the time period when John was preaching and baptizing people at the Jordan River. If it would be helpful in your language, you could state it more clearly. Alternate translation: [John was preaching and baptizing people when]
- [TW] day (ταῖς ἡμέραις): The term “day” generally refers to the time it takes for the alternating periods of light and darkness in the sky to complete one cycle (that is, 24 hours). However, in the Bible the same term is often used to refer to a shorter period of time (such as the time between sunrise and sunset) or a longer period of time that is often not specified. “Day” is sometimes used in contrast to “night.” In these cases, the term refers to the period of time when the sky is light. The term may also refer to a specific point in time, such as “today.” Sometimes the term “day” is used figuratively to refer to a longer period of time, such as the “day of Yahweh” or “last days.” Some languages will use a different expression to translate these figurative uses or will translate “day” non-figuratively.
- [TW] Jesus, Jesus Christ, Christ Jesus (Ἰησοῦς): Jesus is God’s Son. The name “Jesus” means “Yahweh saves.” The term “Christ” is a title that means “anointed one” and is another word for Messiah. The two names are often combined as “Jesus Christ” or “Christ Jesus.” These names emphasize that God’s Son is the Messiah, who came to save people from being punished eternally for their sins. In a miraculous way, the Holy Spirit caused the eternal Son of God to be born as a human being. His mother was told by an angel to call him “Jesus” because he was destined to save people from their sins. Jesus did many miracles that revealed that he is God and that he is the Christ, or the Messiah.
- [TW] Nazareth, Nazarene (Ναζαρὲτ): Nazareth is a town in the region of Galilee in northern Israel. It is about 100 kilometers north of Jerusalem, and it takes about three to five days to travel there on foot. Joseph and Mary were from Nazareth, and this is where they raised Jesus. That is why Jesus was known as “the Nazarene.” Many of the Jews living in Nazareth did not respect Jesus’ teaching because he had grown up among them, and they thought he was just an ordinary person. Once, when Jesus was teaching in the synagogue at Nazareths, the Jews there tried to kill him because he claimed to be the Messiah and had rebuked them for rejecting him.
- [TW] Galilee, Galilean (τῆς Γαλιλαίας): Galilee was the most northern region of Israel, just north of Samaria. A “Galilean” was a person who lived in Galilee or who lived in Galilee. Galilee, Samaria, and Judea were the three main provinces of Israel during New Testament times. Galilee is bordered on the east by a large lake called the “Sea of Galilee.” Jesus grew up and lived in the town of Nazareth in Galilee.
- [TW] baptize, baptized, baptism (ἐβαπτίσθη): In the New Testament, the terms “baptize” and “baptism” usually refer to ritually bathing a Christian with water to show that he has been cleansed from sin and has been united with Christ.
- [TW] Jordan River, Jordan (Ἰορδάνην): The Jordan River is a river that flows from north to south, and forms the eastern boundary of the land that was called Canaan. Today, the Jordan River separates Israel on its west from Jordan on its east. The Jordan River flows through the Sea of Galilee and then empties into the Dead Sea. When Joshua led the Israelites into Canaan, they had to cross the Jordan River. It was too deep to cross normally, but God miraculously stopped the river from flowing so they could walk across the river bed.
- [TW] John (the Baptist) (Ἰωάννου): John was the son of Zechariah and Elizabeth. Since “John” was a common name, he is often called “John the Baptist” to distinguish him from the other people named John, such as the Apostle John. John was the prophet whom God sent to prepare people to believe in and follow the Messiah. John told people to confess their sins, turn to God, and stop sinning, so that they would be ready to receive the Messiah. John baptized many people in water as a sign that they were sorry for their sins and were turning away from them.

**(b) Checkpoints:** ADD-NOTHING, KEEP-HISTORY

**(d) en-general:** In those days it happened that Jesus came from Nazareth in Galilee and was baptized by John in the Jordan.

**(d) ja-seeker:** そのころ、イエスはガリラヤのナザレから来て、ヨルダン川でヨハネから洗礼を受けられました。

**(e) Human review:** pending

### Mrk.1.10

**(a) Base text:** καὶ εὐθὺς ἀναβαίνων ἐκ τοῦ ὕδατος εἶδεν σχιζομένους τοὺς οὐρανοὺς καὶ τὸ πνεῦμα ὡς περιστερὰν καταβαῖνον εἰς αὐτόν·

- variant: ἐκ (base word; other reading: ἀπὸ (t=apo) from - G0575=PREP in: TR+Byz)
- variant: ὡς (base word; other reading: ὡσεὶ (t=hōsei) as - G5616=PREP in: TR+Byz)
- variant: εἰς (base word; other reading: ἐπ᾽ (t=ep᾽) upon - G1909=PREP in: TR+Byz)

**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| καὶ | καί | G2532 | and | conjunction |
| εὐθὺς | εὐθέως | G2112 | immediately | adverb |
| ἀναβαίνων | ἀναβαίνω | G0305 | to ascend | verb, present active participle, nominative singular masculine |
| ἐκ | ἐκ | G1537 | out from | preposition |
| τοῦ | ὁ | G3588 | the/this/who | article, genitive singular neuter |
| ὕδατος | ὕδωρ, ὕδατος | G5204 | water | noun, genitive singular neuter |
| εἶδεν | εἴδω | G1492 | to perceive | verb, aorist active indicative, third person singular |
| σχιζομένους | σχίζω | G4977 | to split | verb, present passive participle, accusative plural masculine |
| τοὺς | ὁ | G3588 | the/this/who | article, accusative plural masculine |
| οὐρανοὺς | οὐρανός | G3772 | heaven | noun, accusative plural masculine |
| καὶ | καί | G2532 | and | conjunction |
| τὸ | ὁ | G3588 | the/this/who | article, accusative singular neuter |
| πνεῦμα | πνεῦμα | G4151 | spirit/breath | noun, accusative singular neuter |
| ὡς | ὡς | G5613 | which/how | particle |
| περιστερὰν | περιστερά | G4058 | dove | noun, accusative singular feminine |
| καταβαῖνον | καταβαίνω | G2597 | to come/go down | verb, present active participle, accusative singular neuter |
| εἰς | εἰς | G1519 | toward | preposition |
| αὐτόν· | αὐτός | G0846 | he/she/it/self | personal pronoun, accusative singular masculine |

**(b) Context notes** (unreviewed):
- [TN] figs explicit: εὐθὺς ἀναβαίνων ἐκ τοῦ ὕδατος, εἶδεν: Here, the word immediately indicates that as soon as John baptized Jesus, Jesus saw the heavens being split open as he was coming up out of the water. If it would be helpful in your language, you could make that idea more explicit. Alternate translation: [right away, as he was coming up out of the water, he saw]
- [TN] figs explicit: ἀναβαίνων ἐκ τοῦ ὕδατος: Here Mark implies that Jesus was in the Jordan River when he was baptized. Afterwards, he came up out of the river. If it would be helpful in your language, you could make that idea more explicit. Alternate translation: [leaving the water of the river] or [stepping out of the river]
- [TN] figs explicit: εἶδεν σχιζομένους τοὺς οὐρανοὺς, καὶ: Here Mark is referring to a phenomenon in which heaven and earth are connected in a special way so that someone or something can move from one place to the other. Jesus was able to see this happening. If it would be helpful in your language, you could state more explicitly what it means for the heavens to be split open. Alternate translation: [he could see the heavens being split open to connect heaven and earth, and he saw] or [he saw the entrance to the heavens opening and]
- [TN] figs simile: τὸ Πνεῦμα ὡς περιστερὰν καταβαῖνον ἐπ’ αὐτόν: The phrase like a dove could mean: (1) the Spirit looked like a dove as he was coming down upon Jesus. Alternate translation: [the Spirit coming down on him, looking like a dove]; or (2) the Spirit descended upon Jesus as a dove descends from the sky toward the ground. Alternate translation: [the Spirit coming down on him as a dove comes down to earth]
- [TN] figs explicit: καταβαῖνον ἐπ’ αὐτόν: Here Mark implies that the Spirit came down from the heavens. If it would be helpful in your language, you could make this idea more explicit. Alternate translation: [coming down on him from the heavens]
- [TW] heaven, sky, heavens, heavenly (οὐρανοὺς): The term that is translated as “heaven” usually refers to where God lives. The same word can also mean “sky,” depending on the context. The term “heavens” refers to everything we see above the earth, including the sun, moon, and stars. It also includes the heavenly bodies, such as far-off planets, that we cannot directly see from the earth. The term “sky” refers to the blue expanse above the earth that has clouds and the air we breathe. Often the sun and moon are also said to be “up in the sky.” In some contexts in the Bible, the word “heaven” could refer to either the sky or the place where God lives.
- [TW] Holy Spirit, Spirit of God, Spirit of the Lord, Spirit (Πνεῦμα): These terms all refer to the Holy Spirit, who is God. The one true God exists eternally as the Father, the Son, and the Holy Spirit. The Holy Spirit is also referred to as “the Spirit” and “Spirit of Yahweh” and “Spirit of truth.” Because the Holy Spirit is God, he is absolutely holy, infinitely pure, and morally perfect in all his nature and in everything he does. Along with the Father and the Son, the Holy Spirit was active in creating the world.
- [TW] dove, pigeon, turtledove (περιστερὰν): Doves and pigeons are two kinds of small, gray-brown birds that look similar. A dove is often thought of as being lighter in color, almost white. Some languages have two different names for them, while others use the same name for both. Doves and pigeons were used in sacrifices to God, especially for people who could not afford to buy a larger animal. A dove brought the leaf of an olive tree to Noah when the flood waters were going down.
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτόν (Him) = Ἰησοῦς (1:9).
- [OSS note, not sourced] heavens torn open: Isaiah prayed 'Oh that you would tear the heavens and come down' (Isa 64:1). The dove may recall the Spirit over the waters at creation (Gen 1:2) and Noah's dove (Gen 8).

**(b) Checkpoints:** ADD-NOTHING, TRINITY

**(d) en-general:** And immediately, as he was coming up out of the water, he saw the heavens being torn open and the Spirit coming down on him like a dove.
- note: Isaiah prayed that God would tear the heavens and come down (Isa 64:1).
- for a human to decide: eis auton: "on him" or "into him".

**(d) ja-seeker:** そして、水から上がるとすぐ、天が裂けて、［神の］霊が鳩のように自分の上に降って来るのをご覧になりました。
- note: イザヤは「天を裂いて降りて来てください」と祈りました（イザヤ書64章1節）。

**(e) Human review:** pending

### Mrk.1.11

**(a) Base text:** καὶ φωνὴ ἐγένετο ἐκ τῶν οὐρανῶν· σὺ εἶ ὁ υἱός μου ὁ ἀγαπητός, ἐν σοὶ εὐδόκησα.

- variant: σοὶ (base word; other reading: ᾧ (T=hō) whom - G3739=R-DSM in: TR+Byz)

**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| καὶ | καί | G2532 | and | conjunction |
| φωνὴ | φωνή | G5456 | voice/sound | noun, nominative singular feminine |
| ἐγένετο | γίνομαι | G1096 | to be | verb, aorist middle deponent indicative, third person singular |
| ἐκ | ἐκ | G1537 | out from | preposition |
| τῶν | ὁ | G3588 | the/this/who | article, genitive plural masculine |
| οὐρανῶν· | οὐρανός | G3772 | heaven | noun, genitive plural masculine |
| σὺ | σύ | G4771 | you | personal pronoun, second person nominative singular |
| εἶ | εἰμί | G1510 | to be | verb, present active indicative, second person singular |
| ὁ | ὁ | G3588 | the/this/who | article, nominative singular masculine |
| υἱός | υἱός | G5207 | son | noun, nominative singular masculine |
| μου | ἐγώ | G3165 | I/we | personal pronoun, first person genitive singular |
| ὁ | ὁ | G3588 | the/this/who | article, nominative singular masculine |
| ἀγαπητός, | ἀγαπητός | G0027 | beloved | adjective, nominative singular masculine |
| ἐν | ἐν | G1722 | in/on/among | preposition |
| σοὶ | σύ | G4771 | you | personal pronoun, second person dative singular |
| εὐδόκησα.¶ | εὐδοκέω | G2106 | to delight | verb, aorist active indicative, first person singular |

**(b) Context notes** (unreviewed):
- [TN] figs synecdoche: φωνὴ ἐγένετο: Mark is using voice to represent the person who is speaking, which is God the Father. If it would be helpful in your language, you could use a comparable expression or state the meaning plainly. Alternate translation: [a person spoke] or [God the Father spoke]
- [TN] guidelines sonofgodprinciples: ὁ Υἱός μου ὁ ἀγαπητός: Son is an important title for Jesus that describes his relationship with God the Father.
- [TW] heaven, sky, heavens, heavenly (τῶν οὐρανῶν): The term that is translated as “heaven” usually refers to where God lives. The same word can also mean “sky,” depending on the context. The term “heavens” refers to everything we see above the earth, including the sun, moon, and stars. It also includes the heavenly bodies, such as far-off planets, that we cannot directly see from the earth. The term “sky” refers to the blue expanse above the earth that has clouds and the air we breathe. Often the sun and moon are also said to be “up in the sky.” In some contexts in the Bible, the word “heaven” could refer to either the sky or the place where God lives.
- [TW] Son of God, the Son (ὁ Υἱός): The term “Son of God” refers to Jesus, the Word of God, who came into the world as a human being. He is also often referred to as “the Son.” The Son of God has the same nature as God the Father, and is fully God. God the Father, God the Son, and God the Holy Spirit are all of one essence. Unlike human sons, the Son of God has always existed.
- [TW] beloved (ὁ ἀγαπητός): The term “beloved” is an expression of affection that describes someone who is loved and dear to someone else. The term “beloved” literally means “loved (one)” or “(who is) loved.” God refers to Jesus as his “beloved Son.” In their letters to Christian churches, the apostles frequently address their fellow believers as “beloved.”
- [TW] delight (εὐδόκησα): The term “delight” means great pleasure or great joy. To “delight in” something means to “to take pleasure in” or “take joy in” or “be happy about” it. If a person “delights in” something, it means that he enjoys it very much. When something is very agreeable or pleasing it is called “delightful.” The expression “my delight is in the law of Yahweh” could be translated as “the law of Yahweh gives me great joy” or “I love to obey the laws of Yahweh” or “I am happy when I obey Yahweh’s commands.”
- [MACULA] syntax: predicate (ὁ υἱός μου ὁ ἀγαπητός): MACULA marks "ὁ υἱός μου ὁ ἀγαπητός" (the Son of Me the beloved) as the predicate and "Σὺ" (You) as the subject.
- [MACULA] who the pronouns refer to: MACULA participant referents: Σὺ (You) = Ἰησοῦς (1:9); μου (of Me) = φωνὴ; σοὶ (You) = Ἰησοῦς (1:9).
- [OSS note, not sourced] the voice: The words echo Ps 2:7 (the King as God's son) and Isa 42:1 (the servant in whom God delights).

**(b) Checkpoints:** ADD-NOTHING, TRINITY, MESSIAH-SON

**(d) en-general:** And a voice came from the heavens: "You are my Son, the beloved; in you I am well pleased."
- note: The words echo Ps 2:7 and Isa 42:1.

**(d) ja-seeker:** すると天から声がしました。「あなたはわたしの愛する子。わたしはあなたを喜ぶ。」
- note: この言葉は詩篇2篇7節とイザヤ書42章1節を思い出させます。

**(e) Human review:** pending

### Mrk.1.12

**(a) Base text:** Καὶ εὐθὺς τὸ πνεῦμα αὐτὸν ἐκβάλλει εἰς τὴν ἔρημον.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| Καὶ | καί | G2532 | and | conjunction |
| εὐθὺς | εὐθέως | G2112 | immediately | adverb |
| τὸ | ὁ | G3588 | the/this/who | article, nominative singular neuter |
| πνεῦμα | πνεῦμα | G4151 | spirit/breath | noun, nominative singular neuter |
| αὐτὸν | αὐτός | G0846 | he/she/it/self | personal pronoun, accusative singular masculine |
| ἐκβάλλει | ἐκβάλλω | G1544 | to expel | verb, present active indicative, third person singular |
| εἰς | εἰς | G1519 | toward | preposition |
| τὴν | ὁ | G3588 | the/this/who | article, accusative singular feminine |
| ἔρημον. | ἔρημος | G2048 | deserted | adjective, accusative singular feminine |

**(b) Context notes** (unreviewed):
- [TN] figs metaphor: αὐτὸν ἐκβάλλει: Here Mark speaks as if the Spirit physically picked up Jesus and casts him out into the wilderness. He means that the Spirit compelled Jesus to go to the wilderness, although he did not force Jesus to go against his will. If it would be helpful in your language, you could use a comparable figure of speech or state the meaning plainly. Alternate translation: [compels him to go] or [leads him out]
- [TW] Holy Spirit, Spirit of God, Spirit of the Lord, Spirit (Πνεῦμα): These terms all refer to the Holy Spirit, who is God. The one true God exists eternally as the Father, the Son, and the Holy Spirit. The Holy Spirit is also referred to as “the Spirit” and “Spirit of Yahweh” and “Spirit of truth.” Because the Holy Spirit is God, he is absolutely holy, infinitely pure, and morally perfect in all his nature and in everything he does. Along with the Father and the Son, the Holy Spirit was active in creating the world.
- [TW] desert, wilderness (ἔρημον): A desert, or wilderness, is a dry, barren place where very few plants and trees can grow. A desert is a land area with a dry climate and few plants or animals. Because of the harsh conditions, very few people can live in the desert, so it is also referred to as “wilderness.” “Wilderness” conveys the meaning of being remote, desolate and isolated from people.
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτὸν (Him) = Ἰησοῦς (1:9).

**(b) Checkpoints:** ADD-NOTHING, TRINITY

**(d) en-general:** And immediately the Spirit drove him out into the wilderness.

**(d) ja-seeker:** それからすぐに、［神の］霊はイエスを荒野へ追いやられました。

**(e) Human review:** pending

### Mrk.1.13

**(a) Base text:** καὶ ἦν ἐν τῇ ἐρήμῳ τεσσεράκοντα ἡμέρας πειραζόμενος ὑπὸ τοῦ σατανᾶ καὶ ἦν μετὰ τῶν θηρίων· καὶ οἱ ἄγγελοι διηκόνουν αὐτῷ.

- variant: ἐκεῖ (in TR+Byz)

**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| καὶ | καί | G2532 | and | conjunction |
| ἦν | εἰμί | G1510 | to be | verb, imperfect active indicative, third person singular |
| ἐν | ἐν | G1722 | in/on/among | preposition |
| τῇ | ὁ | G3588 | the/this/who | article, dative singular feminine |
| ἐρήμῳ | ἔρημος | G2048 | deserted | adjective, dative singular feminine |
| τεσσεράκοντα | τεσσαράκοντα | G5062 | forty | adjective, nominative |
| ἡμέρας | ἡμέρα | G2250 | day | noun, accusative plural feminine |
| πειραζόμενος | πειράζω | G3985 | to test/tempt | verb, present passive participle, nominative singular masculine |
| ὑπὸ | ὑπό | G5259 | by/under | preposition |
| τοῦ | ὁ | G3588 | the/this/who | article, genitive singular masculine |
| σατανᾶ | Σατανᾶς | G4567 | Satan | noun, genitive singular masculine, title |
| καὶ | καί | G2532 | and | conjunction |
| ἦν | εἰμί | G1510 | to be | verb, imperfect active indicative, third person singular |
| μετὰ | μετά | G3326 | with/after | preposition |
| τῶν | ὁ | G3588 | the/this/who | article, genitive plural neuter |
| θηρίων· | θηρίον | G2342 | wild animal | noun, genitive plural neuter |
| καὶ | καί | G2532 | and | conjunction |
| οἱ | ὁ | G3588 | the/this/who | article, nominative plural masculine |
| ἄγγελοι | ἄγγελος | G0032 | angel | noun, nominative plural masculine |
| διηκόνουν | διακονέω | G1247 | to serve | verb, imperfect active indicative, third person plural |
| αὐτῷ.¶ | αὐτός | G0846 | he/she/it/self | personal pronoun, dative singular masculine |

**(b) Context notes** (unreviewed):
- [TN] note: ἦν μετὰ τῶν θηρίων: Alternate translation: [Jesus was living among the wild animals]
- [TW] desert, wilderness (ἐρήμῳ): A desert, or wilderness, is a dry, barren place where very few plants and trees can grow. A desert is a land area with a dry climate and few plants or animals. Because of the harsh conditions, very few people can live in the desert, so it is also referred to as “wilderness.” “Wilderness” conveys the meaning of being remote, desolate and isolated from people.
- [TW] day (ἡμέρας): The term “day” generally refers to the time it takes for the alternating periods of light and darkness in the sky to complete one cycle (that is, 24 hours). However, in the Bible the same term is often used to refer to a shorter period of time (such as the time between sunrise and sunset) or a longer period of time that is often not specified. “Day” is sometimes used in contrast to “night.” In these cases, the term refers to the period of time when the sky is light. The term may also refer to a specific point in time, such as “today.” Sometimes the term “day” is used figuratively to refer to a longer period of time, such as the “day of Yahweh” or “last days.” Some languages will use a different expression to translate these figurative uses or will translate “day” non-figuratively.
- [TW] tempt, temptation (πειραζόμενος): To tempt someone is to try to get that person to do something wrong. A temptation is something that causes a person to want to do something wrong. People are tempted by their own sinful nature and by other people. Satan also tempts people to disobey God and to sin against God by doing wrong things.
- [TW] Satan, devil, evil one (τοῦ Σατανᾶ): Although the devil is a spirit being that God created, he rebelled against God and became God’s enemy. The devil is also called “Satan” and “the evil one.” The devil hates God and all that God created because he wants to take the place of God and be worshiped as God. Satan tempts people to rebel against God. God sent his Son, Jesus, to rescue people from Satan’s control.
- [TW] beast (θηρίων): In the Bible, the term “beast” is often just another way of saying “animal.” A wild beast is a type of animal that lives freely in the forest or fields and has not been trained by people. A domestic beast is an animal that lives with people and is kept for food or for performing work, such as plowing fields. Often the term “livestock” is used to refer to this kind of animal. The Old Testament book of Daniel and the New Testament book of Revelation describe visions which have beasts that represent evil powers and authorities that oppose God. (See: Metaphor)
- [TW] angel, archangel (ἄγγελοι): An angel is a powerful spirit being whom God created. Angels exist to serve God by doing whatever he tells them to do. The term “archangel” refers to the angel who rules or leads all the other angels. The word “angel” literally means “messenger.” The term “archangel” literally means “chief messenger.” The only angel referred to in the Bible as an “archangel” is Michael. In the Bible, angels gave messages to people from God. These messages included instructions about what God wanted the people to do.
- [TW] to minister, ministry (διηκόνουν): In the Bible, the term “ministry” refers to serving others by teaching them about God and caring for their spiritual needs. In the Old Testament, the priests would “minister” to God in the temple by offering sacrifices to him. Their “ministry” also included taking care of the temple and offering prayers to God on behalf of the people. The job of “ministering” to people can include serving them spiritually by teaching them about God.
- [MACULA] who the pronouns refer to: MACULA participant referents: αὐτῷ (to Him) = Ἰησοῦς (1:9).
- [OSS note, not sourced] forty days: Forty recalls Israel's forty years in the wilderness and Moses' and Elijah's forty days (Exod 34:28; 1 Kgs 19:8).

**(b) Checkpoints:** ADD-NOTHING

**(d) en-general:** He was in the wilderness forty days, being tempted by Satan, and he was with the wild animals, and the angels were serving him.
- note: Forty recalls Israel's forty years in the wilderness.

**(d) ja-seeker:** イエスは四十日のあいだ荒野にいて、サタンの試みを受けられました。また野の獣とともにおられ、御使いたちがイエスに仕えていました。
- note: 「四十」は、イスラエルが荒野で過ごした四十年を思い出させます。
- note: 「御使い」は神の使い（天使）です。

**(e) Human review:** pending

### Mrk.1.14

**(a) Base text:** μετὰ δὲ τὸ παραδοθῆναι τὸν Ἰωάννην ἦλθεν ὁ Ἰησοῦς εἰς τὴν Γαλιλαίαν κηρύσσων τὸ εὐαγγέλιον τοῦ θεοῦ

- variant: Καὶ (in SBL+WH+Treg)
- variant: τῆς (in TR+Byz)
- variant: βασιλείας (in TR+Byz)

**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| μετὰ | μετά | G3326 | with/after | preposition |
| δὲ | δέ | G1161 | but/and | conjunction |
| τὸ | ὁ | G3588 | the/this/who | article, accusative singular neuter |
| παραδοθῆναι | παραδίδωμι | G3860 | to deliver | verb, aorist passive infinitive |
| τὸν | ὁ | G3588 | the/this/who | article, accusative singular masculine |
| Ἰωάννην | Ἰωάννης | G2491 | John | noun, accusative singular masculine, name of a person |
| ἦλθεν | ἔρχομαι | G2064 | to come/go | verb, aorist active indicative, third person singular |
| ὁ | ὁ | G3588 | the/this/who | article, nominative singular masculine |
| Ἰησοῦς | Ἰησοῦς | G2424 | Jesus/Joshua | noun, nominative singular masculine, name of a person |
| εἰς | εἰς | G1519 | toward | preposition |
| τὴν | ὁ | G3588 | the/this/who | article, accusative singular feminine |
| Γαλιλαίαν | Γαλιλαία | G1056 | Galilee | noun, accusative singular feminine, name of a place |
| κηρύσσων | κηρύσσω | G2784 | to preach | verb, present active participle, nominative singular masculine |
| τὸ | ὁ | G3588 | the/this/who | article, accusative singular neuter |
| εὐαγγέλιον | εὐαγγέλιον | G2098 | gospel | noun, accusative singular neuter |
| τοῦ | ὁ | G3588 | the/this/who | article, genitive singular masculine |
| θεοῦ | θεός | G2316 | God | noun, genitive singular masculine, title |

**(b) Context notes** (unreviewed):
- [TN] figs activepassive: μετὰ ... τὸ παραδοθῆναι τὸν Ἰωάννην: If your language does not use this passive form, you could express the idea in active form or in another way that is natural in your language. If you need to say who did the action, it is clear from the context (see 6:17-29) that it was the soldiers of King Herod Antipas, the ruler of Galilee. Alternate translation: [after soldiers handed John over to the authorities] or [after the king of Galilee arrested John]
- [TN] figs explicit: ἦλθεν ... εἰς τὴν Γαλιλαίαν: Here Mark implies that Jesus was going back to Galilee, since he had originally come from there to meet John (see 1:9). If it would be helpful in your language, you could make that idea more explicit. Alternate translation: [came to Galilee again] or [returned to Galilee]
- [TN] figs possession: τὸ εὐαγγέλιον τοῦ Θεοῦ: Here, Mark is using the possessive form to describe a gospel that relates to God. More specifically, the gospel could: (1) come from God. Alternate translation: [the gospel that came from God]; or (2) be about God. Alternate translation: [the gospel about God]
- [TW] John (the Baptist) (τὸν Ἰωάννην): John was the son of Zechariah and Elizabeth. Since “John” was a common name, he is often called “John the Baptist” to distinguish him from the other people named John, such as the Apostle John. John was the prophet whom God sent to prepare people to believe in and follow the Messiah. John told people to confess their sins, turn to God, and stop sinning, so that they would be ready to receive the Messiah. John baptized many people in water as a sign that they were sorry for their sins and were turning away from them.
- [TW] Jesus, Jesus Christ, Christ Jesus (ὁ Ἰησοῦς): Jesus is God’s Son. The name “Jesus” means “Yahweh saves.” The term “Christ” is a title that means “anointed one” and is another word for Messiah. The two names are often combined as “Jesus Christ” or “Christ Jesus.” These names emphasize that God’s Son is the Messiah, who came to save people from being punished eternally for their sins. In a miraculous way, the Holy Spirit caused the eternal Son of God to be born as a human being. His mother was told by an angel to call him “Jesus” because he was destined to save people from their sins. Jesus did many miracles that revealed that he is God and that he is the Christ, or the Messiah.
- [TW] Galilee, Galilean (τὴν Γαλιλαίαν): Galilee was the most northern region of Israel, just north of Samaria. A “Galilean” was a person who lived in Galilee or who lived in Galilee. Galilee, Samaria, and Judea were the three main provinces of Israel during New Testament times. Galilee is bordered on the east by a large lake called the “Sea of Galilee.” Jesus grew up and lived in the town of Nazareth in Galilee.
- [TW] preach, preaching, preacher, proclaim, proclamation (κηρύσσων): To “preach” means to speak to a group of people, teaching them about God and urging them to obey him. To “proclaim” means to announce or declare something publicly and boldly. Often preaching is done by one person to a large group of people. It is usually spoken, not written. “Preaching” and “teaching” are similar, but are not exactly the same. “Preaching” mainly refers to publicly proclaiming spiritual or moral truth, and urging the audience to respond. “Teaching” is a term that emphasizes instruction, that is, giving people information or teaching them how to do something.
- [TW] good news, gospel (εὐαγγέλιον): The term “gospel” literally means “good news” and refers to a message or announcement that tells people something that benefits them and makes them glad. In the Bible, this term usually refers to the message about God’s salvation for people through Jesus’ sacrifice on the cross. In most English Bibles, “good news” is usually translated as “gospel” and is also used in phrases such as, the “gospel of Jesus Christ,” the “gospel of God” and the “gospel of the kingdom.”
- [TW] God (τοῦ Θεοῦ): In the Bible, the term “God” refers to the eternal being who created the universe out of nothing. God exists as Father, Son, and Holy Spirit. God’s personal name is “Yahweh.” God has always existed; he existed before anything else existed, and he will continue to exist forever. He is the only true God and has authority over everything in the universe. God is perfectly righteous, infinitely wise, holy, sinless, just, merciful, and loving.

**(b) Checkpoints:** ADD-NOTHING, KEEP-HISTORY, NIC-ONE-GOD, GOSPEL-KINGDOM

**(d) en-general:** After John was handed over, Jesus came into Galilee, proclaiming the good news of God
- note: John was handed over to prison by Herod Antipas (Mark 6:17).

**(d) ja-seeker:** ヨハネが引き渡された後、イエスはガリラヤに行き、神のよい知らせを宣べ伝えて、
- note: ヨハネは領主ヘロデ・アンティパスによって牢に入れられました（マルコ6章17節）。

**(e) Human review:** pending

### Mrk.1.15

**(a) Base text:** καὶ λέγων ὅτι πεπλήρωται ὁ καιρὸς καὶ ἤγγικεν ἡ βασιλεία τοῦ θεοῦ· μετανοεῖτε καὶ πιστεύετε ἐν τῷ εὐαγγελίῳ.


**(b) Words** (Greek, lemma, Strong's, sense, grammar):

| Greek | Lemma | Strong's | Sense | Grammar |
|---|---|---|---|---|
| καὶ | καί | G2532 | and | conjunction |
| λέγων | λέγω | G3004 | to speak | verb, present active participle, nominative singular masculine |
| ὅτι | ὅτι | G3754 | that/since | conjunction |
| πεπλήρωται | πληρόω | G4137 | to fulfill | verb, perfect passive indicative, third person singular |
| ὁ | ὁ | G3588 | the/this/who | article, nominative singular masculine |
| καιρὸς | καιρός | G2540 | time/right time | noun, nominative singular masculine |
| καὶ | καί | G2532 | and | conjunction |
| ἤγγικεν | ἐγγίζω | G1448 | to come near | verb, perfect active indicative, third person singular |
| ἡ | ὁ | G3588 | the/this/who | article, nominative singular feminine |
| βασιλεία | βασιλεία | G0932 | kingdom | noun, nominative singular feminine |
| τοῦ | ὁ | G3588 | the/this/who | article, genitive singular masculine |
| θεοῦ· | θεός | G2316 | God | noun, genitive singular masculine, title |
| μετανοεῖτε | μετανοέω | G3340 | to repent | verb, present active imperative, second person plural |
| καὶ | καί | G2532 | and | conjunction |
| πιστεύετε | πιστεύω | G4100 | to trust (in) | verb, present active imperative, second person plural |
| ἐν | ἐν | G1722 | in/on/among | preposition |
| τῷ | ὁ | G3588 | the/this/who | article, dative singular neuter |
| εὐαγγελίῳ.¶ | εὐαγγέλιον | G2098 | gospel | noun, dative singular neuter |

**(b) Context notes** (unreviewed):
- [TN] figs idiom: πεπλήρωται ὁ καιρὸς: When time has been fulfilled, that means that it is now the moment that God has appointed for something to happen. If it would be helpful in your language, you could use a comparable phrase or state the meaning plainly. Alternate translation: [The time that God appointed has arrived] or [The time is right]
- [TN] figs explicit: ἤγγικεν: Here Mark uses this phrase in the sense of near in time. If it would be helpful in your language, you could make this idea more explicit. Alternate translation: [is about to begin] or [is about to happen]
- [TW] fulfill, fulfilled, carried out (πεπλήρωται): The term “fulfill” means to complete or accomplish something that was expected. When a prophecy is fulfilled, it means that God causes to happen what was predicted in the prophecy. If a person fulfills a promise or a vow, it means that he does what he has promised to do. To fulfill a responsibility means to do the task that was assigned or required.
- [TW] age, era, time (καιρὸς): Used in this sense the term “age” refers to a time period. Other words used to express an extended period of time include “era” and “season.” Jesus refers to “this age” as the present time when evil, sin, and disobedience toward God fill the earth. There will be a future age when righteousness will reign in a new heaven and a new earth.
- [TW] kingdom of God, kingdom of heaven (Βασιλεία τοῦ Θεοῦ): The terms “kingdom of God” and “kingdom of heaven” both refer to God’s rule and authority over his people and over all creation. The Jews often used the term “heaven” to refer to God, to avoid saying his name directly. (See: metonymy) In the New Testament book that Matthew wrote, he referred to God’s kingdom as “the kingdom of heaven,” probably because he was writing primarily for a Jewish audience. The kingdom of God refers to God ruling people spiritually as well as ruling over the physical world.
- [TW] repent, repentance (μετανοεῖτε): The terms “repent” and “repentance” refer to turning away from sin and turning back to God. To “repent” literally means to “change one’s mind.” In the Bible, “repent” usually means to turn away from a sinful, human way of thinking and acting, and to turn to God’s way of thinking and acting. When people truly repent of their sins, God forgives them and helps them start obeying him.
- [TW] believe, believer, belief, unbeliever, unbelief (πιστεύετε): The terms “believe” and “believe in” are closely related, but have slightly different meanings: To believe something is to accept or trust that it is true. To believe someone is to acknowledge that what that person has said is true. To “believe in” someone means to “trust in” that person. It means to trust that the person is who he says he is, that he always speaks the truth, and that he will do what he has promised to do.
- [TW] good news, gospel (εὐαγγελίῳ): The term “gospel” literally means “good news” and refers to a message or announcement that tells people something that benefits them and makes them glad. In the Bible, this term usually refers to the message about God’s salvation for people through Jesus’ sacrifice on the cross. In most English Bibles, “good news” is usually translated as “gospel” and is also used in phrases such as, the “gospel of Jesus Christ,” the “gospel of God” and the “gospel of the kingdom.”

**(b) Checkpoints:** ADD-NOTHING, NIC-ONE-GOD, CROSS-SIN-REPENT, GOSPEL-KINGDOM

**(d) en-general:** and saying, "The time has been fulfilled, and the kingdom of God has come near. Repent and believe in the good news."
- note: The kingdom of God is God's own reign, promised by the prophets.

**(d) ja-seeker:** こう言われました。「時が満ち、神の国が近づきました。悔い改めて、よい知らせを信じなさい。」
- note: 「神の国」は、神ご自身が王として治められることです。

**(e) Human review:** pending

