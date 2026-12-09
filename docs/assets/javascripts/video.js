// MLVerse — click-to-play for the homepage intro video.
// Without JavaScript the player is a plain link to the video on YouTube.
// With it, a click swaps the thumbnail for an embedded player from
// youtube-nocookie.com, so nothing else from YouTube loads before the reader
// chooses to watch.
document.addEventListener("click", function (event) {
  var link = event.target.closest ? event.target.closest("a[data-mv-video]") : null;
  if (!link || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) {
    return; // let new-tab / new-window clicks behave as normal links
  }
  event.preventDefault();

  var frame = document.createElement("iframe");
  frame.className = "mv-player__frame";
  frame.src = "https://www.youtube-nocookie.com/embed/" +
    encodeURIComponent(link.getAttribute("data-mv-video")) + "?autoplay=1&rel=0";
  frame.title = link.getAttribute("data-mv-title") || "MLVerse intro video";
  frame.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share";
  frame.referrerPolicy = "strict-origin-when-cross-origin";
  frame.allowFullscreen = true;

  var screen = document.createElement("div");
  screen.className = "mv-player__screen mv-player__screen--playing";
  screen.appendChild(frame);
  link.replaceWith(screen);
  frame.focus();
});
