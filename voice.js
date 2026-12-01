// High-quality Neural MP3 Audio Player with Web Speech API fallback
(function () {
  const MALE = /(male|guy|david|mark|alex|aaron|fred|tom|evan|nathan|ryan|eric|christopher|andrew|brian|roger|steffan)/i;
  const FEM = /(female|samantha|zira|aria|jenny|ava|allison|susan|victoria|karen)/i;
  let preferredVoice = null;
  let preferredKoVoice = null;
  let currentAudio = null;
  let speakSeq = 0;

  function loadVoices() {
    if (!("speechSynthesis" in window)) return;
    const allVoices = window.speechSynthesis.getVoices();
    const enAll = allVoices.filter((v) => /^en[-_]US/i.test(v.lang));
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

  function stopCurrent() {
    if (currentAudio) {
      try {
        currentAudio.onended = null;
        currentAudio.onerror = null;
        currentAudio.pause();
        currentAudio.currentTime = 0;
      } catch (e) {
        // ignore audio stop errors
      }
      currentAudio = null;
    }
    if ("speechSynthesis" in window) {
      try {
        window.speechSynthesis.cancel();
      } catch (e) {
        // ignore speech errors
      }
    }
  }

  window.stopSpeaking = function () {
    speakSeq += 1;
    stopCurrent();
  };

  function speakEnglishFallback(text, seq) {
    if (seq !== speakSeq || !("speechSynthesis" in window) || !text) return;
    try {
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = "en-US";
      u.rate = 0.95;
      if (preferredVoice) u.voice = preferredVoice;
      window.speechSynthesis.speak(u);
    } catch (e) {
      // ignore speech errors
    }
  }

  function speakKoreanFallback(text, seq, onFinish) {
    if (seq !== speakSeq || !("speechSynthesis" in window) || !text) {
      setTimeout(onFinish, 1400);
      return;
    }
    try {
      let started = false;
      let startTimer = setTimeout(() => {
        if (!started && seq === speakSeq) {
          startTimer = setTimeout(onFinish, 1100);
        }
      }, 700);
      const maxTimer = setTimeout(onFinish, Math.max(4500, text.length * 220));
      const done = () => {
        if (startTimer) clearTimeout(startTimer);
        clearTimeout(maxTimer);
        onFinish();
      };
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = "ko-KR";
      u.rate = 1.05;
      if (preferredKoVoice) u.voice = preferredKoVoice;
      u.onstart = () => {
        started = true;
        if (startTimer) {
          clearTimeout(startTimer);
          startTimer = null;
        }
      };
      u.onend = done;
      u.onerror = () => {
        if (started) done();
        else {
          if (startTimer) clearTimeout(startTimer);
          setTimeout(done, 1400);
        }
      };
      window.speechSynthesis.speak(u);
    } catch (e) {
      setTimeout(onFinish, 1400);
    }
  }

  function playMp3(url, seq, onDone, onAutoplayBlocked, onErrorFallback) {
    const audio = new Audio(url);
    audio.preload = "auto";
    currentAudio = audio;

    audio.onended = () => {
      if (seq !== speakSeq) return;
      currentAudio = null;
      if (onDone) onDone();
    };
    audio.onerror = () => {
      if (seq !== speakSeq) return;
      currentAudio = null;
      if (onErrorFallback) onErrorFallback();
      else if (onDone) onDone();
    };

    try {
      const p = audio.play();
      if (p && typeof p.catch === "function") {
        p.catch((err) => {
          if (seq !== speakSeq) return;
          currentAudio = null;
          if (err && err.name === "NotAllowedError") {
            if (onAutoplayBlocked) onAutoplayBlocked();
            else if (onDone) onDone();
          } else {
            if (onErrorFallback) onErrorFallback();
            else if (onDone) onDone();
          }
        });
      }
    } catch (e) {
      if (seq !== speakSeq) return;
      currentAudio = null;
      if (onErrorFallback) onErrorFallback();
      else if (onDone) onDone();
    }
  }

  window.speakEnglish = function (text, audioUrl) {
    const seq = ++speakSeq;
    stopCurrent();
    if (audioUrl) {
      playMp3(audioUrl, seq, null, null, () => speakEnglishFallback(text, seq));
    } else {
      speakEnglishFallback(text, seq);
    }
  };

  window.speakKorean = function (text, onEnd, audioUrl) {
    const seq = ++speakSeq;
    stopCurrent();
    let finished = false;
    const finish = () => {
      if (finished) return;
      finished = true;
      if (seq === speakSeq && typeof onEnd === "function") {
        onEnd();
      }
    };

    if (audioUrl) {
      playMp3(
        audioUrl,
        seq,
        finish,
        () => setTimeout(finish, 1400),
        () => speakKoreanFallback(text, seq, finish)
      );
    } else {
      speakKoreanFallback(text, seq, finish);
    }
  };
})();
