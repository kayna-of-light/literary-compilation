---
name: correspondential-reading
description: Reading a text written in correspondence part by part, from the source text, with Swedenborg, the Word and the library as witnesses, and keeping the work in an extendable YAML reading file. Covers the procedure, the principles of correspondence the reading applies, the rules for text and sources, and the file format. Use when asked to read, interpret or annotate a text in correspondence, or to extend a reading file. Keywords: correspondence, correspondential reading, natural parts, landscape, receiving and claiming, opposite sense, numbers as qualities, right and left, Swedenborg as witness, reading.yaml.
---

# Correspondential Reading

## 1. Task

Read the text part by part:
1. Take each part apart.
2. Determine what every element does in its context.
3. Find the parallels that support this.
4. Apply the principles in §3 to arrive at the reading of the part.
5. Write the reading down.

Nothing else is built around this. The reading rests on the text, the parallels and the principles.

## 2. Procedure

1. **Source text.** Work from the text in its original language, or from the oldest complete witness if the original is lost. A translation is an aid. Note which witness each statement rests on, and where witnesses differ.
2. **Natural parts.** Divide the text where it turns by itself: a new age, place, actor or scene. A part should be readable as one unit.
3. **Elements.** List every actor, thing, act, number, colour, place and direction in the part, with its verse.
4. **Function in context.** For each element, establish:
   - what it does in this part;
   - how it relates to what stands beside it;
   - what came before it and what comes after.

   A thing takes its meaning from its place in the whole, as in a landscape. The same image can carry opposite senses in different places.
5. **Repetition.** Look at where the source text uses the same word for the same thing elsewhere, and where it uses a different word. Check every count against the whole text.
6. **Parallels.** Look for supporting passages:
   - in Swedenborg, read in his own context (§5);
   - in the Word;
   - in the library and its corpora (Nag Hammadi, Kephalaia, and others).

   A parallel supports a reading. It does not replace the analysis of the text.
7. **Reading.** Write the reading of the part from the functions, the parallels and the principles. Keep three things apart:
   - what the text states;
   - what the reading is;
   - who holds the reading (§7).
8. **Open points.** Where an element does not yet open, record it as open. Do not force it; later parts often show what it is.

## 3. Principles of correspondence

**One life, received or claimed.**
- There is one life, and no creature has life of its own.
- Receiving requires a self that experiences the life as its own. The same self can claim it as its own.
- Claiming adds nothing. It turns what is given toward the self.
- So the opposite of a thing is not a second thing. It is the same life, in the same quality, turned, and in such texts it keeps the same image and often the same word.

**Quality and state.**
- A quality has no state of its own. What it shows depends on what works in it.
- Received, a quality is one state; claimed, it is the opposite state. The subject and the context decide which.

**Numbers are qualities, not amounts, places, sizes or sums.**
- **2:** love and wisdom, good and truth.
- **3:** one and the same thing changing through the degrees, celestial, spiritual and natural, every part the same.
- **5:** how a thing has structure and exists as a whole, its layers present throughout.
- **7:** fulfilment and rest, the indivisible steps of regeneration, holiness. Its opposite is the profane.

These qualities are indivisible as primes are in arithmetic. The rule is spiritual, not arithmetical: the inner works by rules that its natural expression shows outwardly. Composite numbers are read from their qualities.

A number never stands alone. It gives a quality to the subject it is said of. Primes other than 2, 3, 5 and 7 are read from the states before and after them, and left open where they stay open.

See *The Resolution of the Finite Mind* (data/02_Swedenborgian_Theology).

**Right and left.**
- They come from facing: the east is the ruling love, before the face.
- To the right is the south, where the light is full: the understanding.
- To the left is the weaker light: the rational, which receives the warmth of love and draws its strength from it.

*Heaven and Hell* §§141–151. In the hells the south is also to the right (§151).

**Selfhood.** Selfhood is the vessel that must form before it can receive. It becomes an obstacle only when it claims. Its power is not removed in regeneration; it is put to good use when good wields it.

**Prophecy as state.**
- A text written from an understanding of a state can trace that state through the history it knows and describe how it concludes.
- Such a text is exact about the state and not about its expression in ultimates: no names, no dates, no outward form.
- The distinction between state and coordinate is set out in *The Future That Cannot Be Remembered Until It Arrives* §2.1 and *The Book That Swedenborg Could Not Finish* §2.3.

## 4. Rules for the text

- **Manuscripts.** Follow the manuscripts, not editors' conjectures. A reading no manuscript supports is not part of the text.
- **Conflicting manuscripts.** Where the manuscripts conflict, or the text conflicts with itself, record both readings and choose neither.
- **Witnesses.** Say which witness a word comes from (original, version, edition, translation). A word found in only one witness is marked as such.
- **Additions.** State nothing the text does not state: no adjective, motive, cause, sequence, kinship, character or colour. Details from other books are not imported into the text.
- **Universals.** Test every "only", "never", "every", "first", count and "nowhere else" against the whole text.
- **Silence.** Silence is not a statement. "X is not said" is not "not X".
- **Tensions.** A tension in the text is recorded as a tension, not smoothed over.

## 5. Swedenborg as a witness

- **Context.** Swedenborg explains an image in the passage before him. Where the Word mostly uses an image in one sense, he explains it in that sense. In another text the same image may function otherwise. A dog, for example, may show loyalty.
- **Read the whole section** and the passage it explains. Take over the way of seeing (function and context), then return to the text being read.
- **Opposite sense.** Images often carry an opposite sense, and he frequently states it.
- **Quote** with work and section, and check every quotation in his text.
- **Use him.** A reading supported by him and adding nothing to the text is what is wanted.
- **The method is the key, not the author.** The library details a method of correspondence broader than Swedenborg; he is one witness among its texts.

## 6. Rules for writing

- **Additions.** Every statement about the text must be in the text. An added detail undermines the whole reading.
- **No framework of your own** (tests, criteria, laws, statistics) is put around the reading. A framework calls for filling, and it gets filled with what is not there.
- **Report checks accurately:** what was checked, against what, and how. A reread is not a verification.
- **References** are full bibliographic references, never author and year alone.
- **Library first.** Read the relevant library documents before writing about them.
- **A failed search is repeated** before a question is recorded as open.
- **Final check.** After writing, check every statement against the whole source text. If an independent check is used, report its result unedited.

## 7. The reading file

One YAML file per text, at `research/<project>/reading.yaml`.

- `meta`: the work, the source text and its witnesses, the translation used as an aid, the conventions.
- `sources`: each source with an `id` and a full `citation`, including its licence where it matters.
- `whole_text_notes`: notes that concern the text as a whole.
- `parts`: one entry per natural part:
  - `id` and `ref` (verse range);
  - `title`, which only names what happens;
  - `source_text`: per verse, every available witness under its own key (original language, ancient versions, editions);
  - witnesses whose text cannot be given (for example for copyright) listed with their siglum, extent and edition;
  - `translation`: the aid, in full;
  - `departures`: where the translation departs from the source text or the manuscripts;
  - `notes`;
  - `images`: every image and element of the part, as the source text names it. Each has `term` (the source-language form as it stands in the text), `gloss`, `verses`, the form in other witnesses where it is preserved (`aramaic`, `greek`), `swedenborg`: his closest statements on the image itself, and `rules`: his statements of a rule that applies to the image directly (the opposite sense, numbers as qualities, animals, colours, right and left, the Lord appearing according to the receiver, selfhood, removal of evils and the like), each labelled with the rule. Both are quoted word for word with `ref` (work and section) and, where the statement belongs to his exposition of a passage the text retells, `passage`. Search all his theological works, not a selection, and record in the sources which works were searched. This list reports what the sources say; it does not interpret. When nothing is given, a `note` says whether nothing was found or nothing has been searched yet;
  - `reading` (empty until written).

Each note has:
- `kind`: `text` (what the text says), `source_language` (word evidence in the source text), `manuscript` (variants, editors' changes), `parallel` (Swedenborg, the Word, the library), `reading` (a correspondential reading) or `open` (unanswered question);
- `ref`, `note`, `source` (source id with locator);
- for readings, a `status`:
  - `owner`: given by the owner of the library;
  - `owner_accepted`: proposed and accepted, with its support;
  - `proposed`: not yet accepted;
  - `withdrawn`: shown wrong. It is kept, with the reason, so it is not proposed again.

Extend the file as the reading proceeds. Notes shown wrong are marked `withdrawn`, never deleted.
