// Pointed Hebrew or Aramaic words in (a JSON list of [word, plain] on stdin), pronunciation letters out (a JSON list in
// the same order on stdout). plain turns off the library's qamets hatuf word list, for a Qal perfect verb that is
// spelled like a noun on that list.
// The letters are the SBL academic style of the hebrew-transliteration library (Charles Loder, MIT), with a dot between
// syllables as the Berean tables print them. A word the library cannot read comes back null; the caller keeps the tables' letters.
import { transliterate } from "hebrew-transliteration";

let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (d) => (input += d));
process.stdin.on("end", () => {
  const out = [];
  for (const [word, plain] of JSON.parse(input)) {
    try {
      out.push(transliterate(word, plain ? { SYLLABLE_SEPARATOR: "·", qametsQatan: false } : { SYLLABLE_SEPARATOR: "·" }));
    } catch (e) {
      out.push(null);
    }
  }
  process.stdout.write(JSON.stringify(out));
});
