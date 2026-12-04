// Builds the icon dock and the app count from the list, so a new app is added in one place:
// copy one <li class="app"> block in index.html (and vi/index.html) and change its fields.
(function () {
  var apps = Array.prototype.slice.call(document.querySelectorAll('.apps .app'));
  var dock = document.querySelector('.dock');
  var counts = document.querySelectorAll('[data-count]');
  var SEARCH_FROM = 7; // show the search box once the shelf has this many apps

  Array.prototype.forEach.call(counts, function (el) { el.textContent = apps.length; });

  var top = document.querySelector('.top');
  if (top) {
    var onScroll = function () { top.classList.toggle('is-stuck', window.scrollY > 8); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  if (dock) {
    apps.forEach(function (app, i) {
      var icon = app.querySelector('.app__icon img');
      var li = document.createElement('li');
      li.style.setProperty('--i', i);
      var a = document.createElement('a');
      a.href = '#' + app.id;
      a.style.setProperty('--app', getComputedStyle(app).getPropertyValue('--app'));
      var img = document.createElement('img');
      img.src = icon.getAttribute('src');
      img.alt = '';
      img.width = 76; img.height = 76;
      var label = document.createElement('span');
      label.textContent = app.dataset.name;
      a.append(img, label);
      li.append(a);
      dock.append(li);
    });
    requestAnimationFrame(function () { dock.classList.add('is-ready'); });
  }

  var search = document.querySelector('.search');
  if (search && apps.length >= SEARCH_FROM) {
    search.hidden = false;
    var input = search.querySelector('input');
    var empty = document.querySelector('.empty');
    input.addEventListener('input', function () {
      var q = input.value.trim().toLowerCase();
      var shown = 0;
      apps.forEach(function (app) {
        var match = !q || app.textContent.toLowerCase().indexOf(q) !== -1;
        app.hidden = !match;
        if (match) shown++;
      });
      if (empty) empty.hidden = shown !== 0;
    });
  }
})();
