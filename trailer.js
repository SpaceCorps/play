// Native controls and the YouTube link also work without autoplay.
const trailer = document.querySelector(".trailer video");
if (trailer && "IntersectionObserver" in window) {
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  let visible = false;
  let autoStart = true;

  function updatePlayback() {
    if (!visible || document.hidden) {
      if (!trailer.paused) {
        autoStart = trailer.muted;
        trailer.pause();
      }
    } else if (autoStart && !reduced.matches && !navigator.connection?.saveData) {
      autoStart = false;
      trailer.play().catch(() => {
        // Browser policy may require a click. Leave native controls available.
      });
    }
  }

  trailer.addEventListener("play", () => { autoStart = false; });
  document.addEventListener("visibilitychange", updatePlayback);
  new IntersectionObserver(([entry]) => {
    visible = entry.intersectionRatio >= 0.35;
    updatePlayback();
  }, { threshold: 0.35 }).observe(trailer);
}
