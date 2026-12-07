/* Run before any page script in every automated browser (scripts/quiet_browser.py, scripts/ui_check.mjs), so a test
   never makes a sound on the machine it runs on. Chrome's --mute-audio does not silence speechSynthesis on macOS: the
   text goes to the system speech service. So speaking and playing are replaced by functions that only record the call:
   window.__spoken holds {text, lang} for each utterance, window.__played the source of each media element. */
(function () {
  window.__spoken = window.__spoken || [];
  window.__played = window.__played || [];
  var say = function (u) { window.__spoken.push({ text: u && u.text, lang: u && u.lang }); };
  try {
    if (window.speechSynthesis) {
      window.speechSynthesis.cancel();
      if (window.SpeechSynthesis) window.SpeechSynthesis.prototype.speak = say;
      window.speechSynthesis.speak = say;
    }
  } catch (e) {}
  try { HTMLMediaElement.prototype.play = function () { window.__played.push(this.currentSrc || this.src || ''); return Promise.resolve(); }; } catch (e) {}
})();
