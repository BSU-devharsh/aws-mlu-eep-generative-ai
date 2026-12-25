/*
 * Make search results show their text, and make a clicked result show its match.
 *
 * Three faults, all confirmed against the live site with the query "artex":
 *
 * 1. Index terms are listed as separate results that link to #index-N. Those anchors are empty
 *    spans, most of them after the reference list at the end of a chapter. Sphinx finds no text
 *    there, makeSearchSummary returns null, appendChild(null) throws, and the reader sees a bare
 *    link that leads to the bottom of a very long page.
 *
 * 2. Nothing is highlighted on the page a result opens. sphinx_highlight.js skips its work when
 *    `Search` is defined, which it takes to mean "this is the search page". This theme loads
 *    searchtools.js on every page for the Ctrl+K dialog, so the work is always skipped.
 *
 * 3. A result opens at the top of its chapter, and the summary often comes from the hidden
 *    print-only table of contents rather than from the text.
 *
 * So this file gives each result a passage from the text with the match marked, points the link
 * at the section that holds it, folds index entries into the result for the same page, and marks
 * and scrolls to the match on the page that opens. It also sends links from the general index to
 * the passage instead of the empty span. Escape clears the marks, as Sphinx intended.
 *
 * If anything here fails, the original Sphinx behavior is used.
 */
(function () {
  "use strict";

  var INDEX = /#index-\d+$/;
  // Sections that repeat a term without explaining it. They are used only if nothing else matches.
  var LOW = new RegExp("^(references|learning-objectives|key-terms|review-questions|practice-questions|answer-key|" +
    "chapter-summary)");
  var BLOCKS = "h1,h2,h3,h4,h5,h6,p,li,td,th,dt,dd,figcaption,pre";
  var SKIP = "script,style,svg,textarea,select,button,mjx-container,.math,.headerlink,.mermaid,.highlighted";
  var WORD = "[\\p{L}\\p{N}_]";
  var MAX_MARKS = 3000;

  function ready(fn) {
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fn);
    else fn();
  }

  function clean(text) { return text.replace(/\s+/g, " ").trim(); }

  /* ---------- What to look for ---------- */

  // A finder returns the [start, end] pairs of its matches in a text.
  function literal(c) { return "\\u{" + c.codePointAt(0).toString(16) + "}"; }

  function escapeText(text) { return Array.from(text).map(literal).join(""); }

  function run(re, text, accept) {
    var out = [], m;
    re.lastIndex = 0;
    while ((m = re.exec(text))) {
      var start = m.index + m[1].length;
      if (!accept || accept(m[2])) out.push([start, start + m[2].length]);
      re.lastIndex = Math.max(start + m[2].length, start + 1);
    }
    return out;
  }

  // Whole words with the same stem, as the search itself compares them: policies finds policy, and not police.
  // A longer word also finds the words that begin with it. "ai" does not match "said" or "aim".
  function wordFinder(word) {
    var stemmer = typeof Stemmer === "function" ? new Stemmer() : null;
    var stem = stemmer ? stemmer.stemWord(word) : word, n = 0;
    while (n < stem.length && n < word.length && stem[n] === word[n]) n += 1;
    if (stem.length > 4 && n === stem.length) n -= 1;          // studied -> studi, study
    var re = new RegExp("(^|(?!" + WORD + ")[^])(" + escapeText(word.slice(0, Math.max(n, 1))) + WORD + "*)", "giu");
    return function (text) {
      return run(re, text, function (found) {
        found = found.toLowerCase();
        return found === word || (word.length > 3 && found.indexOf(word) === 0) ||
          (stemmer !== null && stemmer.stemWord(found) === stem);
      });
    };
  }

  // A phrase matches across spaces, line breaks, and hyphens: "supply chain" finds "supply-chain".
  function phraseFinder(phrases) {
    var body = phrases.slice().sort(function (a, b) { return b.length - a.length; }).map(function (p) {
      return p.split(/[\s\u2010-\u2015-]+/).filter(Boolean).map(escapeText).join("[\\s\\u2010-\\u2015\\-]+");
    }).join("|");
    var re = new RegExp("(^|(?!" + WORD + ")[^])(" + body + ")", "giu");
    return function (text) { return run(re, text, null); };
  }

  function together(finders) {
    return function (text) {
      var all = [], out = [];
      finders.forEach(function (f) { all = all.concat(f(text)); });
      all.sort(function (a, b) { return a[0] - b[0] || b[1] - a[1]; });
      all.forEach(function (m) { if (!out.length || m[0] >= out[out.length - 1][1]) out.push(m); });
      return out;
    };
  }

  function wordsOf(query) {
    var parts = typeof splitQuery === "function" ? splitQuery(query.trim()) : query.trim().split(/\s+/);
    var stops = typeof stopwords !== "undefined" ? stopwords : [], out = [];
    parts.forEach(function (part) {
      var word = part.toLowerCase();
      if (word && stops.indexOf(word) === -1 && !/^\d+$/.test(word) && out.indexOf(word) === -1) out.push(word);
    });
    return out;
  }

  // An index term can hold two names or a remark: "Host discovery / ping sweep", "Mise en examen (France)".
  function phrasesOf(phrase) {
    var out = [], text = clean(phrase || "").replace(/^["']+|["']+$/g, "");
    function add(p) { p = clean(p); if (p.length > 2 && out.indexOf(p) === -1) out.push(p); }
    add(text);
    text.split(/\s+\/\s+/).forEach(function (p) { add(p); add(p.replace(/\([^)]*\)/g, " ")); });
    return out;
  }

  /* ---------- Finding the passage ---------- */

  function articleOf(doc) {
    return doc.querySelector("article.bd-article") || doc.querySelector('[role="main"]') || doc.body;
  }

  function headingOf(section) {
    for (var el = section && section.firstElementChild; el; el = el.nextElementSibling)
      if (/^H[1-6]$/.test(el.tagName)) return el;
    return null;
  }

  function titleOf(section) {
    var h = headingOf(section);
    return h ? clean(h.textContent).replace(/#$/, "").trim() : "";
  }

  function isLow(el) {
    for (var s = el.closest("section[id]"); s; s = s.parentElement && s.parentElement.closest("section[id]"))
      if (LOW.test(s.id)) return true;
    return false;
  }

  // Score every innermost block in scope. The whole phrase wins, then more words, then a heading, then the first.
  function scan(scope, query) {
    var words = wordsOf(query).map(function (w) { return wordFinder(w); });
    var phrases = phrasesOf(query);
    if (phrases.length === 1 && wordsOf(query)[0] === phrases[0].toLowerCase()) phrases = [];
    var whole = phrases.length ? phraseFinder(phrases) : null;
    if (!words.length && !whole) return null;
    var hits = [], best = null, phraseSeen = false;
    scope.querySelectorAll(BLOCKS).forEach(function (el) {
      if (el.querySelector(BLOCKS)) return;
      var text = el.textContent, n = 0;
      words.forEach(function (find) { if (find(text).length) n += 1; });
      var full = whole ? whole(text).length > 0 : false;
      if (!n && !full) return;
      phraseSeen = phraseSeen || full;
      var heading = /^H[1-6]$/.test(el.tagName);
      var score = n + (full ? words.length + 0.5 : 0) + (heading ? 0.4 : 0) - (el.tagName === "PRE" ? 0.2 : 0) -
        (isLow(el) ? 0.6 : 0);
      var hit = { el: el, score: score, heading: heading, section: el.closest("section[id]") };
      hits.push(hit);
      if (!best || score > best.score) best = hit;
    });
    if (!best) return null;
    var each = together(words);
    return { best: best, hits: hits, find: phraseSeen ? whole : each, each: each };
  }

  function otherSections(found, limit) {
    var seen = [], floor = found.best.score - 0.95;
    found.hits.forEach(function (hit) {
      if (!hit.section || hit.section === found.best.section || hit.score < floor || isLow(hit.el)) return;
      for (var i = 0; i < seen.length; i++) if (seen[i].section === hit.section) { seen[i].count += 1; return; }
      if (titleOf(hit.section)) seen.push({ section: hit.section, count: 1, order: seen.length });
    });
    var top = seen.slice().sort(function (a, b) { return b.count - a.count || a.order - b.order; }).slice(0, limit);
    top.sort(function (a, b) { return a.order - b.order; });
    return { list: top, more: seen.length - top.length };
  }

  /* ---------- Marking ---------- */

  function markInto(parent, text, find) {
    var last = 0;
    find(text).forEach(function (m) {
      if (m[0] > last) parent.appendChild(document.createTextNode(text.slice(last, m[0])));
      var span = document.createElement("span");
      span.className = "highlighted";
      span.textContent = text.slice(m[0], m[1]);
      parent.appendChild(span);
      last = m[1];
    });
    if (last < text.length) parent.appendChild(document.createTextNode(text.slice(last)));
  }

  function markPage(scope, find) {
    var walker = document.createTreeWalker(scope, NodeFilter.SHOW_TEXT), nodes = [], node, marks = 0;
    while ((node = walker.nextNode()))
      if (node.nodeValue.trim() && !node.parentElement.closest(SKIP) && find(node.nodeValue).length) nodes.push(node);
    nodes.forEach(function (n) {
      if (marks >= MAX_MARKS) return;
      var box = document.createDocumentFragment();
      markInto(box, n.nodeValue, find);
      marks += box.querySelectorAll(".highlighted").length;
      n.parentNode.replaceChild(box, n);
    });
    return marks;
  }

  /* ---------- The search page ---------- */

  function address(page, query, section) {
    return page + "?highlight=" + encodeURIComponent(query) + (section ? "#" + encodeURIComponent(section.id) : "");
  }

  // The text to show, and what to mark in it. Under a heading, prefer text that has the match itself.
  function passage(found) {
    var hit = found.best;
    if (!hit.heading) return { el: hit.el, find: found.find };
    var under = found.hits.filter(function (h) { return !h.heading && hit.section && hit.section.contains(h.el); });
    var exact = under.filter(function (h) { return found.find(h.el.textContent).length; })[0];
    if (exact) return { el: exact.el, find: found.find };
    // Only the heading has the whole phrase, so show the text below it that has the most of its words.
    under.sort(function (a, b) { return b.score - a.score; });
    if (under.length) return { el: under[0].el, find: found.each };
    var next = headingOf(hit.section) && headingOf(hit.section).nextElementSibling;
    return { el: next && next.tagName === "P" ? next : hit.el, find: found.find };
  }

  function shorten(text, find) {
    text = clean(text);
    var m = find(text)[0], at = m ? m[0] : 0, from = Math.max(0, at - 90), to = Math.min(text.length, from + 260);
    if (from > 0) from = text.indexOf(" ", from) + 1;
    if (to < text.length && text.lastIndexOf(" ", to) > at) to = text.lastIndexOf(" ", to);
    return (from > 0 ? "... " : "") + text.slice(from, to) + (to < text.length ? " ..." : "");
  }

  function searchPage() {
    var query = clean(new URLSearchParams(window.location.search).get("q") || "");
    var results = document.getElementById("search-results");
    var original = Search.makeSearchSummary, parsed = new Map();

    function parse(html) {
      if (!parsed.has(html)) {
        var doc = new DOMParser().parseFromString(html, "text/html");
        doc.querySelectorAll(".headerlink, script, style, #jb-print-docs-body").forEach(function (el) { el.remove(); });
        parsed.set(html, doc);
      }
      return parsed.get(html);
    }

    function link(href, text, find) {
      var a = document.createElement("a");
      a.href = href;
      markInto(a, text, find);
      return a;
    }

    function summarize(html, anchor) {
      var doc = parse(html), scope = articleOf(doc);
      if (anchor && !INDEX.test(anchor)) {
        var target = doc.getElementById(decodeURIComponent(anchor.slice(1)));
        scope = (target && (target.closest("section[id]") || target)) || scope;
      }
      var found = scan(scope, query);
      if (!found) return null;
      var box = document.createElement("div");
      box.className = "search-hit";
      // Sphinx appends the box right after this returns; the result's own link is reachable then.
      Promise.resolve().then(function () {
        var item = box.closest("li"), main = item && item.querySelector("a");
        if (!main) return;
        var page = main.getAttribute("href").split(/[?#]/)[0], section = found.best.section;
        main.href = address(page, query, section);
        // Sphinx marks any run of letters in the title, such as the ai in Reconnaissance. Mark whole words instead.
        var title = main.textContent;
        main.textContent = "";
        markInto(main, title, found.find);
        if (section && titleOf(section) && titleOf(section) !== clean(main.textContent)) {
          var where = document.createElement("p");
          where.className = "search-where";
          where.appendChild(document.createTextNode("In "));
          where.appendChild(link(main.getAttribute("href"), titleOf(section), found.find));
          box.appendChild(where);
        }
        var text = document.createElement("p");
        text.className = "context";
        var show = passage(found);
        markInto(text, shorten(show.el.textContent, show.find), show.find);
        box.appendChild(text);
        var also = otherSections(found, 4);
        if (also.list.length) {
          var p = document.createElement("p");
          p.className = "search-also";
          p.appendChild(document.createTextNode("Also in: "));
          also.list.forEach(function (s, i) {
            if (i) p.appendChild(document.createTextNode("; "));
            p.appendChild(link(address(page, query, s.section), titleOf(s.section), found.find));
          });
          if (also.more > 0)
            p.appendChild(document.createTextNode("; and " + also.more + " more section" + (also.more > 1 ? "s" : "")));
          box.appendChild(p);
        }
      });
      return box;
    }

    Search.makeSearchSummary = function (html, keywords, anchor) {
      var box = null;
      try { box = summarize(html, anchor); } catch (e) { console.warn("search-fix.js:", e); }
      // Never return null: Sphinx would call appendChild(null) and stop.
      return box || original.call(Search, html, keywords, anchor) || document.createElement("p");
    };

    // An index entry repeats the result for its page. Keep one result per page, unless it names a section title.
    function tidy() {
      var items = Array.prototype.slice.call(results.querySelectorAll("ul.search > li")), pages = {}, count = 0;
      items.forEach(function (li) {
        var a = li.querySelector("a");
        if (!a) return;
        if (!li.dataset.page) {
          li.dataset.page = a.getAttribute("href").split(/[?#]/)[0];
          if (INDEX.test(a.getAttribute("href"))) li.dataset.index = "1";
        }
      });
      items.forEach(function (li) { if (!li.dataset.index) pages[li.dataset.page] = li; });
      items.forEach(function (li) {
        if (li.dataset.index && pages[li.dataset.page]) { li.remove(); return; }
        pages[li.dataset.page] = li;
        count += 1;
      });
      var status = results.querySelector(".search-summary"), total = Object.keys(pages).length;
      if (status && /found \d+/.test(status.textContent)) {
        var line = "Search finished, found " + (count === total ? "" : count + " results on ") + total + " page" +
          (total === 1 ? "" : "s") + " matching the search query.";
        if (status.textContent !== line) status.textContent = line;
      }
    }
    new MutationObserver(tidy).observe(results, { childList: true, subtree: true, characterData: true });
  }

  /* ---------- The page a result opens ---------- */

  function contentPage(terms) {
    var scope = articleOf(document), found = scan(scope, terms), hash = window.location.hash;
    if (!found) return;
    var target = hash && !INDEX.test(hash) && document.getElementById(decodeURIComponent(hash.slice(1)));
    var place = (target && target.closest("section[id]")) || found.best.section || scope;
    var block = found.best.el;
    if (!markPage(scope, found.find)) return;

    function visible(el) { return el.getClientRects().length > 0; }
    function firstMark() {
      var inBlock = !target || place.contains(block) ? block.querySelectorAll(".highlighted") : [];
      var list = [].concat(Array.prototype.slice.call(inBlock),
        Array.prototype.slice.call(place.querySelectorAll(".highlighted")));
      return list.filter(visible)[0];
    }
    var moved = false;
    ["wheel", "touchstart", "keydown", "mousedown"].forEach(function (type) {
      window.addEventListener(type, function () { moved = true; }, { passive: true, once: true });
    });
    function show() {
      var mark = !moved && firstMark();
      if (mark) mark.scrollIntoView({ block: "center", behavior: "instant" });
    }
    // Formulas and pictures change the height of the page while it loads, so go back to the match until it settles.
    show();
    window.addEventListener("load", function () {
      show();
      var math = window.MathJax && window.MathJax.startup && window.MathJax.startup.promise;
      if (math && math.then) math.then(show);
      [400, 1500, 3500].forEach(function (ms) { window.setTimeout(show, ms); });
    });
  }

  // Send each entry of the general index to its passage instead of the empty span.
  function indexPage() {
    document.querySelectorAll('.indextable a[href*="#index-"]').forEach(function (a) {
      var first = a.closest("li") && a.closest("li").querySelector("a"), term = clean((first || a).textContent);
      var parts = a.getAttribute("href").split("#");
      a.href = parts[0] + "?highlight=" + encodeURIComponent(term) + "#" + parts[1];
    });
  }

  ready(function () {
    if (typeof RegExp.prototype.exec !== "function" || !window.URLSearchParams || !window.Promise) return;
    try {
      if (document.getElementById("search-results")) {
        if (typeof Search !== "undefined") searchPage();
        return;
      }
      indexPage();
      var url = new URL(window.location.href), terms = url.searchParams.get("highlight");
      if (terms === null) return;
      url.searchParams.delete("highlight");
      window.history.replaceState(window.history.state, "", url);
      contentPage(terms);
    } catch (e) {
      console.warn("search-fix.js:", e);
    }
  });
})();
