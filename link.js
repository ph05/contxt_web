// GitHub Pages has no rewrites, so it answers /refer/…, /post/…, /user/… and /question/… with the 404
// page. This shows the page that belongs to the link instead (refer.html, post.html, user.html or
// question.html, read from this site), and leaves "Nothing here" for any other address. If that page
// can't be read, or takes over four seconds, it opens it at its own address (/refer and the rest), so a
// weak connection never tells an invited person the link is dead. With Contxt installed, iOS opens
// these links in the app and this page never loads.
(function () {
  var match = /^\/(refer|post|user|question)\/[^/]+\/?$/.exec(location.pathname);
  if (!match) return;
  var own = '/' + match[1];
  if (!window.fetch || !window.Promise || !window.DOMParser) {
    location.replace(own);
    return;
  }
  var root = document.documentElement;
  root.classList.add('link-route');
  var settled = false;
  function openOwnPage() {
    if (settled) return;
    settled = true;
    location.replace(own);
  }
  var timer = setTimeout(openOwnPage, 4000);
  var ready = new Promise(function (resolve) {
    if (document.readyState !== 'loading') resolve();
    else document.addEventListener('DOMContentLoaded', resolve);
  });
  var page = fetch(own + '.html', { credentials: 'omit' }).then(function (response) {
    if (!response.ok) throw new Error(String(response.status));
    return response.text();
  });
  Promise.all([page, ready])
    .then(function (done) {
      if (settled) return;
      var doc = new DOMParser().parseFromString(done[0], 'text/html');
      var next = doc.querySelector('main');
      var here = document.querySelector('main');
      if (!next || !here) throw new Error('no main');
      here.parentNode.replaceChild(document.importNode(next, true), here);
      document.title = doc.title;
      settled = true;
      clearTimeout(timer);
      root.classList.remove('link-route');
    })
    .catch(openOwnPage);
})();
