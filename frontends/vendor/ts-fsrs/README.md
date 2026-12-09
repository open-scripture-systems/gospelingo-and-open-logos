# ts-fsrs 6.0.1

The FSRS spaced repetition scheduler by Open Spaced Repetition, MIT licence (LICENSE in this folder).
Source: https://github.com/open-spaced-repetition/ts-fsrs, npm package `ts-fsrs` 6.0.1, file `dist/index.umd.js`, unchanged.

Used by the learning app (/learn/) to decide when a word or phrase comes back for review. The build copies it to
`site/learn/fsrs.js` (scripts/build_site.py) and the app's offline worker keeps it (frontends/learn/sw.js). The app calls it
with plain `Date` objects only, so it does not need `Temporal`, which some browsers (Safari) do not have.
