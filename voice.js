// Native US English Speech Synthesis Helper
(function () {
  const MALE = /(male|guy|david|mark|alex|aaron|fred|tom|evan|nathan|ryan|eric|christopher|andrew|brian|roger|steffan)/i;
  const FEM = /(female|samantha|zira|aria|jenny|ava|allison|susan|victoria|karen)/i;
  let usVoices = [];
  let preferredVoice = null;

  function loadVoices() {
    if (!("speechSynthesis" in window)) return;
    const all = window.speechSynthesis.getVoices().filter((v) => /^en[-_]US/i.test(v.lang));
    usVoices = all;
    preferredVoice =
      all.find((v) => /natural|google us english/i.test(v.name)) ||
      all.find((v) => MALE.test(v.name) && !FEM.test(v.name)) ||
      all[0] ||
      null;
  }

  loadVoices();
  if ("speechSynthesis" in window) {
    window.speechSynthesis.addEventListener("voiceschanged", loadVoices);
  }

  window.speakEnglish = function (text, rate) {
    if (!("speechSynthesis" in window) || !text) return;
    try {
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = "en-US";
      u.rate = rate || 0.95;
      if (preferredVoice) u.voice = preferredVoice;
      window.speechSynthesis.speak(u);
    } catch (e) {
      // ignore speech errors
    }
  };
})();
