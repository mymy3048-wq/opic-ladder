// Native US English & Korean Speech Synthesis Helper
(function () {
  const MALE = /(male|guy|david|mark|alex|aaron|fred|tom|evan|nathan|ryan|eric|christopher|andrew|brian|roger|steffan)/i;
  const FEM = /(female|samantha|zira|aria|jenny|ava|allison|susan|victoria|karen)/i;
  let usVoices = [];
  let preferredVoice = null;
  let preferredKoVoice = null;
  let speakSeq = 0;

  function loadVoices() {
    if (!("speechSynthesis" in window)) return;
    const allVoices = window.speechSynthesis.getVoices();
    const enAll = allVoices.filter((v) => /^en[-_]US/i.test(v.lang));
    usVoices = enAll;
    preferredVoice =
      enAll.find((v) => /natural|google us english/i.test(v.name)) ||
      enAll.find((v) => MALE.test(v.name) && !FEM.test(v.name)) ||
      enAll[0] ||
      null;

    const koAll = allVoices.filter((v) => /^ko([-_]KR)?$/i.test(v.lang));
    preferredKoVoice =
      koAll.find((v) => /natural|google 한국의|yuna|sunhi|heami/i.test(v.name)) ||
      koAll[0] ||
      null;
  }

  loadVoices();
  if ("speechSynthesis" in window) {
    window.speechSynthesis.addEventListener("voiceschanged", loadVoices);
  }

  window.stopSpeaking = function () {
    speakSeq += 1;
    if ("speechSynthesis" in window) {
      try {
        window.speechSynthesis.cancel();
      } catch (e) {
        // ignore speech errors
      }
    }
  };

  window.speakEnglish = function (text, rate) {
    if (!("speechSynthesis" in window) || !text) return;
    speakSeq += 1;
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

  window.speakKorean = function (text, onEnd, rate) {
    const seq = ++speakSeq;
    let finished = false;
    let startTimer = null;
    let maxTimer = null;

    const finish = () => {
      if (finished) return;
      finished = true;
      if (startTimer) clearTimeout(startTimer);
      if (maxTimer) clearTimeout(maxTimer);
      if (seq === speakSeq && typeof onEnd === "function") {
        onEnd();
      }
    };

    if (!("speechSynthesis" in window) || !text) {
      startTimer = setTimeout(finish, 1400);
      return;
    }

    try {
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = "ko-KR";
      u.rate = rate || 1.05;
      if (preferredKoVoice) u.voice = preferredKoVoice;

      let started = false;

      // Fallback if browser blocks autoplay TTS before first user gesture:
      // still keep full sentence focused briefly so the user can read it.
      startTimer = setTimeout(() => {
        if (!finished && !started && seq === speakSeq) {
          startTimer = setTimeout(finish, 1100);
        }
      }, 700);

      u.onstart = () => {
        started = true;
        if (startTimer) {
          clearTimeout(startTimer);
          startTimer = null;
        }
      };
      u.onend = finish;
      u.onerror = () => {
        if (started) {
          finish();
        } else if (!finished && seq === speakSeq) {
          if (startTimer) clearTimeout(startTimer);
          startTimer = setTimeout(finish, 1400);
        }
      };

      // Safety timeout in case Chrome speechSynthesis fails to fire onend
      maxTimer = setTimeout(finish, Math.max(4500, text.length * 220));

      window.speechSynthesis.speak(u);
    } catch (e) {
      startTimer = setTimeout(finish, 1400);
    }
  };
})();
