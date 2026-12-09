(() => {
  const scenes = [...document.querySelectorAll('[data-clip]')];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let api;
  function loadPlayerApi() {
    if (!api) {
      api = new Promise(resolve => {
        window.onYouTubeIframeAPIReady = () => resolve(window.YT);
        const script = document.createElement('script');
        script.src = 'https://www.youtube.com/iframe_api';
        document.head.append(script);
      });
    }
    return api;
  }

  for (const scene of scenes) {
    const button = scene.querySelector('.motion-toggle');
    let player, loading = false, visible = false, paused = false;
    const shouldPlay = () => visible && !document.hidden && !paused && !reduced.matches;
    async function sync() {
      if (!shouldPlay()) {
        if (player?.pauseVideo) player.pauseVideo();
        return;
      }
      if (player?.playVideo) {
        player.mute();
        player.playVideo();
        return;
      }
      if (loading) return;
      loading = true;
      const YT = await loadPlayerApi();
      if (!shouldPlay()) { loading = false; return; }
      const clip = scene.dataset.clip;
      player = new YT.Player(scene.querySelector('.motion-player'), {
        host: 'https://www.youtube-nocookie.com',
        videoId: clip,
        playerVars: { autoplay: 1, mute: 1, playsinline: 1, controls: 0, loop: 1, playlist: clip, disablekb: 1, origin: location.origin },
        events: {
          onReady({target}) {
            const iframe = target.getIframe();
            iframe.tabIndex = -1;
            iframe.title = 'Whimsy performance background';
            sync();
          },
          onStateChange({data}) {
            if (data === YT.PlayerState.PLAYING && !shouldPlay()) { player.pauseVideo(); return; }
            scene.classList.toggle('is-playing', data === YT.PlayerState.PLAYING);
            if (data === YT.PlayerState.PLAYING) button.hidden = false;
          },
          onError() { scene.classList.remove('is-playing'); button.hidden = true; }
        }
      });
    }
    button.addEventListener('click', () => {
      paused = !paused;
      button.textContent = paused ? 'Resume motion' : 'Pause motion';
      sync();
    });
    new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; sync(); }).observe(scene);
    reduced.addEventListener('change', () => { button.hidden = reduced.matches; sync(); });
    document.addEventListener('visibilitychange', sync);
  }
})();
