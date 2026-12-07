/* =========================================================
   jSchools — shared interactions
   Vanilla JavaScript. No frameworks, no tracking.
   ========================================================= */

(function () {
  "use strict";

  const root = document.documentElement.dataset.root || "";
  const $ = (selector, scope) => (scope || document).querySelector(selector);
  const $$ = (selector, scope) => Array.from((scope || document).querySelectorAll(selector));
  const PROGRESS_KEY = "jschools-progress-v1";

  /* ---------------- Small helpers ---------------- */

  function safeStorageGet(key, fallback) {
    try {
      const raw = window.localStorage.getItem(key);
      return raw === null ? fallback : raw;
    } catch (error) {
      return fallback;
    }
  }

  function safeStorageSet(key, value) {
    try {
      window.localStorage.setItem(key, value);
      return true;
    } catch (error) {
      return false;
    }
  }

  let toastTimer = null;
  function showToast(message) {
    let toast = $("[data-toast]");
    if (!toast) {
      toast = document.createElement("div");
      toast.className = "toast";
      toast.setAttribute("data-toast", "");
      toast.setAttribute("role", "status");
      toast.setAttribute("aria-live", "polite");
      document.body.appendChild(toast);
    }
    toast.textContent = message;
    toast.classList.add("is-visible");
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(() => {
      toast.classList.remove("is-visible");
    }, 2200);
  }

  function burstConfetti() {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      return;
    }
    let layer = $("[data-confetti-layer]");
    if (!layer) {
      layer = document.createElement("div");
      layer.className = "confetti-layer";
      layer.setAttribute("data-confetti-layer", "");
      layer.setAttribute("aria-hidden", "true");
      document.body.appendChild(layer);
    }
    const colors = ["#ffd447", "#ff6f61", "#32c6a4", "#62b6ff", "#9274ff", "#ff8fc7"];
    for (let i = 0; i < 28; i += 1) {
      const piece = document.createElement("span");
      piece.className = "confetti";
      piece.style.left = Math.random() * 100 + "%";
      piece.style.background = colors[i % colors.length];
      piece.style.setProperty("--fall-time", (1.35 + Math.random() * 1.1).toFixed(2) + "s");
      piece.style.setProperty("--drift", (Math.random() * 180 - 90).toFixed(0) + "px");
      piece.style.setProperty("--spin", (Math.random() * 900 + 180).toFixed(0) + "deg");
      piece.style.animationDelay = (Math.random() * 0.25).toFixed(2) + "s";
      layer.appendChild(piece);
      window.setTimeout(() => piece.remove(), 3000);
    }
  }

  /* ---------------- Mobile navigation ---------------- */

  const mobileNav = $("[data-mobile-nav]");
  const navBackdrop = $("[data-nav-backdrop]");
  const navToggle = $("[data-nav-toggle]");

  function setMobileNav(open) {
    if (!mobileNav || !navBackdrop || !navToggle) return;
    mobileNav.classList.toggle("is-open", open);
    navBackdrop.classList.toggle("is-open", open);
    navToggle.setAttribute("aria-expanded", String(open));
    mobileNav.setAttribute("aria-hidden", String(!open));
    mobileNav.inert = !open;
    document.body.classList.toggle("no-scroll", open);
    if (open) {
      const first = $("a, button", mobileNav);
      if (first) first.focus();
    } else {
      navToggle.focus();
    }
  }

  if (navToggle) {
    navToggle.addEventListener("click", () => {
      setMobileNav(!mobileNav.classList.contains("is-open"));
    });
  }
  if (navBackdrop) {
    navBackdrop.addEventListener("click", () => setMobileNav(false));
  }
  $$("[data-mobile-nav] a").forEach((link) => {
    link.addEventListener("click", () => setMobileNav(false));
  });

  /* ---------------- Course sidebar drawer ---------------- */

  const courseSidebar = $("[data-course-sidebar]");
  const courseBackdrop = $("[data-course-backdrop]");
  const courseOpen = $("[data-course-open]");
  const courseClose = $("[data-course-close]");
  const drawerQuery = window.matchMedia("(max-width: 1000px)");

  function syncCourseInert() {
    if (!courseSidebar) return;
    courseSidebar.inert = drawerQuery.matches && !courseSidebar.classList.contains("is-open");
  }

  function setCourseDrawer(open) {
    if (!courseSidebar || !courseBackdrop) return;
    courseSidebar.classList.toggle("is-open", open);
    courseBackdrop.classList.toggle("is-open", open);
    if (courseOpen) courseOpen.setAttribute("aria-expanded", String(open));
    document.body.classList.toggle("no-scroll", open);
    syncCourseInert();
    if (open) {
      const closeButton = $("[data-course-close]", courseSidebar);
      if (closeButton) closeButton.focus();
    } else if (courseOpen) {
      courseOpen.focus();
    }
  }

  if (courseOpen) courseOpen.addEventListener("click", () => setCourseDrawer(true));
  if (courseClose) courseClose.addEventListener("click", () => setCourseDrawer(false));
  if (courseBackdrop) courseBackdrop.addEventListener("click", () => setCourseDrawer(false));
  if (drawerQuery.addEventListener) {
    drawerQuery.addEventListener("change", syncCourseInert);
  }
  syncCourseInert();
  if (courseSidebar) {
    $$("a", courseSidebar).forEach((link) => {
      link.addEventListener("click", () => {
        if (window.innerWidth <= 1000) setCourseDrawer(false);
      });
    });
  }

  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    if (mobileNav && mobileNav.classList.contains("is-open")) setMobileNav(false);
    if (courseSidebar && courseSidebar.classList.contains("is-open")) setCourseDrawer(false);
  });

  /* ---------------- Progress ---------------- */

  function readProgress() {
    const raw = safeStorageGet(PROGRESS_KEY, "{}");
    try {
      const parsed = JSON.parse(raw);
      return parsed && typeof parsed === "object" ? parsed : {};
    } catch (error) {
      return {};
    }
  }

  function writeProgress(progress) {
    safeStorageSet(PROGRESS_KEY, JSON.stringify(progress));
  }

  function isDone(lessonId) {
    return Boolean(readProgress()[lessonId]);
  }

  function doneInCourse(course) {
    const progress = readProgress();
    return Object.keys(progress).filter((key) => progress[key] && key.startsWith(course + "/")).length;
  }

  function setDone(lessonId, done) {
    const progress = readProgress();
    if (done) {
      progress[lessonId] = 1;
    } else {
      delete progress[lessonId];
    }
    writeProgress(progress);
    updateProgressUI();
  }

  function updateProgressUI() {
    const progress = readProgress();
    const totalDone = Object.keys(progress).filter((key) => progress[key]).length;

    $$("[data-xp-count]").forEach((node) => {
      node.textContent = String(totalDone * 10);
    });

    $$("[data-course-progress]").forEach((node) => {
      const course = node.dataset.courseProgress;
      const total = Number(node.dataset.total || 0);
      const done = doneInCourse(course);
      const fill = $(".progress-fill", node);
      const copy = $("[data-progress-text]", node) || $("[data-progress-text]", node.closest(".hub-card") || document);
      if (fill) fill.style.width = total ? Math.min(100, (done / total) * 100) + "%" : "0%";
      if (copy) copy.textContent = done + " / " + total + " done";
    });

    $$("[data-course-card]").forEach((card) => {
      const course = card.dataset.courseCard;
      const total = Number(card.dataset.total || 0);
      const done = doneInCourse(course);
      const fill = $(".card-progress-fill", card);
      const copy = $(".card-progress-copy", card);
      if (fill) fill.style.width = total ? Math.min(100, (done / total) * 100) + "%" : "0%";
      if (copy) copy.textContent = done + "/" + total + " done";
      card.dataset.started = done > 0 ? "true" : "false";
    });

    $$("[data-lesson-id]").forEach((node) => {
      if (!node.classList.contains("mark-done")) {
        node.classList.toggle("is-complete", Boolean(progress[node.dataset.lessonId]));
      }
    });

    $$("[data-mark-done]").forEach((button) => {
      const done = Boolean(progress[button.dataset.markDone]);
      button.classList.toggle("is-complete", done);
      button.setAttribute("aria-pressed", String(done));
      const label = $(".mark-label", button);
      if (label) label.textContent = done ? "Completed — click to undo" : "Mark lesson complete";
    });
  }

  $$("[data-mark-done]").forEach((button) => {
    button.addEventListener("click", () => {
      const lessonId = button.dataset.markDone;
      const next = !isDone(lessonId);
      setDone(lessonId, next);
      if (next) {
        burstConfetti();
        showToast("Nice work! +10 XP");
      } else {
        showToast("Progress removed.");
      }
    });
  });

  updateProgressUI();

  /* ---------------- Copy buttons ---------------- */

  async function copyText(text) {
    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(text);
        return true;
      }
    } catch (error) {
      /* fall through to the old-school method */
    }
    const area = document.createElement("textarea");
    area.value = text;
    area.setAttribute("readonly", "");
    area.style.position = "fixed";
    area.style.opacity = "0";
    document.body.appendChild(area);
    area.select();
    let ok = false;
    try {
      ok = document.execCommand("copy");
    } catch (error) {
      ok = false;
    }
    area.remove();
    return ok;
  }

  $$("[data-copy]").forEach((button) => {
    button.addEventListener("click", async () => {
      const card = button.closest(".code-card");
      const code = card ? $("code", card) : null;
      if (!code) return;
      const copied = await copyText(code.innerText);
      if (!copied) {
        showToast("Copy didn't work — select the code manually.");
        return;
      }
      const original = button.getAttribute("aria-label") || "Copy code";
      button.textContent = "Copied!";
      button.setAttribute("aria-label", "Code copied");
      window.setTimeout(() => {
        button.textContent = "Copy";
        button.setAttribute("aria-label", original);
      }, 1600);
    });
  });

  /* ---------------- Lesson quizzes ---------------- */

  $$("[data-lesson-quiz]").forEach((quiz) => {
    const button = $(".quiz-check", quiz);
    const result = $(".quiz-result", quiz);
    const questions = $$(".quiz-question", quiz);
    if (!button) return;
    let checked = false;

    function clearQuiz() {
      checked = false;
      button.textContent = "Check answers";
      if (result) result.textContent = "";
      questions.forEach((question) => {
        question.classList.remove("is-correct", "is-wrong", "is-answered");
        $$(".quiz-option", question).forEach((option) => option.classList.remove("is-correct", "is-wrong"));
        $$("input", question).forEach((input) => {
          input.checked = false;
          input.disabled = false;
        });
      });
    }

    button.addEventListener("click", () => {
      if (checked) {
        clearQuiz();
        return;
      }

      let answered = 0;
      let correctCount = 0;

      questions.forEach((question) => {
        const inputs = $$("input[type=radio]", question);
        const selected = inputs.find((input) => input.checked);
        if (!selected) return;
        answered += 1;
        const correctIndex = Number(question.dataset.correct);
        const isCorrect = Number(selected.value) === correctIndex;
        if (isCorrect) correctCount += 1;
        question.classList.add("is-answered", isCorrect ? "is-correct" : "is-wrong");
        $$(".quiz-option", question).forEach((option) => {
          const input = $("input", option);
          if (!input) return;
          const value = Number(input.value);
          if (value === correctIndex) option.classList.add("is-correct");
          if (input === selected && !isCorrect) option.classList.add("is-wrong");
        });
        inputs.forEach((input) => {
          input.disabled = true;
        });
      });

      if (answered !== questions.length) {
        showToast("Choose an answer for every question first.");
        questions.forEach((question) => {
          const inputs = $$("input[type=radio]", question);
          if (!inputs.some((input) => input.checked)) {
            question.classList.remove("is-correct", "is-wrong", "is-answered");
            $$(".quiz-option", question).forEach((option) => option.classList.remove("is-correct", "is-wrong"));
            inputs.forEach((input) => { input.disabled = false; });
          }
        });
        return;
      }

      checked = true;
      button.textContent = "Try again";
      if (result) {
        result.textContent = correctCount + " out of " + questions.length + " correct" +
          (correctCount === questions.length ? " — perfect!" : ".");
      }
      if (correctCount === questions.length) {
        burstConfetti();
      }
    });
  });

  /* ---------------- Global search ---------------- */

  const searchDialog = $("#searchDialog");
  const searchInput = $("#searchInput");
  const searchResults = $("#searchResults");
  const searchHint = $("#searchHint");
  const searchData = Array.isArray(window.JSCHOOLS_SEARCH) ? window.JSCHOOLS_SEARCH : [];

  function openSearch() {
    if (!searchDialog) return;
    if (typeof searchDialog.showModal === "function" && !searchDialog.open) {
      searchDialog.showModal();
    } else {
      searchDialog.setAttribute("open", "");
    }
    renderSearch(searchInput ? searchInput.value : "");
    window.setTimeout(() => searchInput && searchInput.focus(), 30);
  }

  function closeSearch() {
    if (!searchDialog) return;
    if (typeof searchDialog.close === "function" && searchDialog.open) {
      searchDialog.close();
    } else {
      searchDialog.removeAttribute("open");
    }
  }

  function resultElements(item) {
    const a = document.createElement("a");
    a.className = "search-result";
    a.href = root + item.url;

    const badge = document.createElement("span");
    badge.className = "search-result-badge";
    badge.textContent = item.badge || "→";

    const copy = document.createElement("span");
    const title = document.createElement("strong");
    title.textContent = item.title;
    const desc = document.createElement("small");
    desc.textContent = item.description || "";
    copy.appendChild(title);
    if (item.description) copy.appendChild(desc);

    const arrow = document.createElement("span");
    arrow.className = "search-result-arrow";
    arrow.textContent = "↗";

    a.append(badge, copy, arrow);
    return a;
  }

  function renderSearch(query) {
    if (!searchResults) return;
    searchResults.textContent = "";
    const q = (query || "").trim().toLowerCase();

    if (!q) {
      if (searchHint) searchHint.textContent = "Popular starting points";
      searchData
        .filter((item) => item.kind === "course")
        .slice(0, 6)
        .forEach((item) => searchResults.appendChild(resultElements(item)));
      return;
    }

    if (searchHint) searchHint.textContent = "Best matches";
    const words = q.split(/\s+/).filter(Boolean);
    const matches = searchData
      .map((item) => {
        const haystack = (item.title + " " + item.description + " " + (item.tags || "") + " " + item.kind).toLowerCase();
        let score = 0;
        words.forEach((word) => {
          if (haystack.includes(word)) score += 1;
          if (item.title.toLowerCase().startsWith(word)) score += 2;
        });
        return { item, score };
      })
      .filter((entry) => entry.score > 0)
      .sort((a, b) => b.score - a.score)
      .slice(0, 12);

    if (!matches.length) {
      const empty = document.createElement("div");
      empty.className = "search-empty";
      const strong = document.createElement("strong");
      strong.textContent = "No matches yet";
      const p = document.createElement("p");
      p.textContent = "Try a language name like Python, a topic like loops, or a word like project.";
      empty.append(strong, p);
      searchResults.appendChild(empty);
      return;
    }

    matches.forEach((entry) => searchResults.appendChild(resultElements(entry.item)));
  }

  $$("[data-search-open]").forEach((button) => {
    button.addEventListener("click", openSearch);
  });
  $$("[data-search-close]").forEach((button) => {
    button.addEventListener("click", closeSearch);
  });
  if (searchInput) {
    searchInput.addEventListener("input", (event) => renderSearch(event.target.value));
    searchInput.addEventListener("keydown", (event) => {
      if (event.key === "Enter") {
        const first = $(".search-result", searchResults);
        if (first) {
          event.preventDefault();
          first.click();
        }
      }
    });
  }
  if (searchDialog) {
    searchDialog.addEventListener("click", (event) => {
      if (event.target === searchDialog) closeSearch();
    });
  }

  document.addEventListener("keydown", (event) => {
    const tag = (event.target && event.target.tagName) || "";
    const typing = /INPUT|TEXTAREA|SELECT/.test(tag) || (event.target && event.target.isContentEditable);
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
      event.preventDefault();
      openSearch();
    } else if (event.key === "/" && !typing) {
      event.preventDefault();
      openSearch();
    }
  });

  /* ---------------- Quiz Zone ---------------- */

  const quizZone = $("[data-quiz-zone]");
  if (quizZone) {
    const dataNode = $("#quizZoneData");
    let questions = [];
    try {
      questions = JSON.parse(dataNode ? dataNode.textContent : "[]");
    } catch (error) {
      questions = [];
    }

    const headCount = $("[data-quiz-count]", quizZone);
    const headScore = $("[data-quiz-score]", quizZone);
    const fill = $("[data-quiz-progress]", quizZone);
    const body = $("[data-quiz-body]", quizZone);
    let index = 0;
    let score = 0;
    let locked = false;

    function updateHead() {
      if (headCount) headCount.textContent = "Question " + Math.min(index + 1, questions.length) + " of " + questions.length;
      if (headScore) headScore.textContent = "Score " + score;
      if (fill) fill.style.width = questions.length ? ((index / questions.length) * 100) + "%" : "0%";
    }

    function finish() {
      if (fill) fill.style.width = "100%";
      const percent = questions.length ? Math.round((score / questions.length) * 100) : 0;
      let message = "Keep practising — every coder starts somewhere!";
      let badge = "🌱";
      if (percent >= 90) { message = "Outstanding! You're a code wizard."; badge = "🏆"; }
      else if (percent >= 70) { message = "Brilliant work! You know your stuff."; badge = "🌟"; }
      else if (percent >= 50) { message = "Nice going! A little more practice and you'll fly."; badge = "🚀"; }

      if (headCount) headCount.textContent = "Quiz complete";
      body.innerHTML = "";
      const done = document.createElement("div");
      done.className = "quiz-done";
      done.innerHTML =
        '<div class="quiz-done-badge" aria-hidden="true">' + badge + "</div>" +
        "<h2>" + message + "</h2>" +
        '<p class="quiz-done-score">' + score + '<small>out of ' + questions.length + "</small></p>" +
        '<p class="muted">Want a fresh mix? Play again or explore a lesson that surprised you.</p>' +
        '<div class="quiz-next-row" style="justify-content:center;">' +
        '<button class="btn btn-primary" type="button" data-quiz-restart>Play again</button>' +
        '<a class="btn" href="' + root + 'languages.html">Browse languages</a>' +
        "</div>";
      body.appendChild(done);
      if (percent >= 70) burstConfetti();
      const restart = $("[data-quiz-restart]", done);
      restart.addEventListener("click", () => {
        index = 0;
        score = 0;
        locked = false;
        render();
      });
    }

    function render() {
      if (!body) return;
      if (index >= questions.length) {
        finish();
        return;
      }
      locked = false;
      updateHead();
      const question = questions[index];
      body.innerHTML =
        '<div class="quiz-game-body">' +
        '<p class="quiz-question-count">' + (question.language || "Mixed quiz") + "</p>" +
        '<h2 id="quizQuestionText">' + question.question + "</h2>" +
        '<div class="quiz-answer-list" role="group" aria-labelledby="quizQuestionText"></div>' +
        '<div class="quiz-feedback-slot" aria-live="polite"></div>' +
        '<div class="quiz-next-row"></div>' +
        "</div>";
      const list = $(".quiz-answer-list", body);
      const slot = $(".quiz-feedback-slot", body);
      const nextRow = $(".quiz-next-row", body);
      const letters = ["A", "B", "C", "D"];

      question.options.forEach((option, optionIndex) => {
        const answer = document.createElement("button");
        answer.type = "button";
        answer.className = "quiz-answer";
        const key = document.createElement("span");
        key.className = "quiz-answer-key";
        key.textContent = letters[optionIndex];
        const text = document.createElement("span");
        text.textContent = option;
        answer.append(key, text);
        answer.addEventListener("click", () => {
          if (locked) return;
          locked = true;
          const correct = optionIndex === question.answer;
          if (correct) score += 1;
          $$(".quiz-answer", list).forEach((button, buttonIndex) => {
            button.disabled = true;
            if (buttonIndex === question.answer) button.classList.add("is-correct");
            if (buttonIndex === optionIndex && !correct) button.classList.add("is-wrong");
          });
          updateHead();
          slot.innerHTML = '<div class="quiz-feedback"><strong>' +
            (correct ? "Correct!" : "Not quite.") + "</strong>" +
            (question.explain || "") + "</div>";
          const next = document.createElement("button");
          next.type = "button";
          next.className = "btn btn-primary";
          next.textContent = index === questions.length - 1 ? "See my score" : "Next question";
          next.addEventListener("click", () => {
            index += 1;
            render();
          });
          nextRow.appendChild(next);
          next.focus();
        });
        list.appendChild(answer);
      });
    }

    if (questions.length) {
      render();
    } else if (body) {
      body.innerHTML = '<div class="quiz-done"><h2>Quiz coming soon</h2><p>The questions are taking a quick coding break.</p></div>';
    }
  }

  /* ---------------- Language category filter ---------------- */

  const filterChips = $$(".filter-chip[data-filter]");
  if (filterChips.length) {
    const categorySections = $$("[data-category]");
    filterChips.forEach((chip) => {
      chip.addEventListener("click", () => {
        const filter = chip.dataset.filter;
        filterChips.forEach((other) => {
          other.setAttribute("aria-pressed", String(other === chip));
        });
        categorySections.forEach((section) => {
          section.hidden = filter !== "all" && section.dataset.category !== filter;
        });
      });
    });
  }

  /* ---------------- Glossary filter ---------------- */

  const glossaryInput = $("[data-glossary-search]");
  if (glossaryInput) {
    const cards = $$(".term-card");
    const groups = $$(".glossary-group");
    const empty = $("[data-glossary-empty]");
    const count = $("[data-glossary-count]");
    const update = () => {
      const q = glossaryInput.value.trim().toLowerCase();
      let visible = 0;
      cards.forEach((card) => {
        const match = !q || card.textContent.toLowerCase().includes(q);
        card.hidden = !match;
        if (match) visible += 1;
      });
      groups.forEach((group) => {
        group.hidden = !$$(".term-card:not([hidden])", group).length;
      });
      if (empty) empty.hidden = visible !== 0;
      if (count) count.textContent = visible + (visible === 1 ? " term" : " terms");
    };
    glossaryInput.addEventListener("input", update);
    update();
  }

  /* ---------------- Misc ---------------- */

  $$("[data-current-year]").forEach((node) => {
    node.textContent = String(new Date().getFullYear());
  });
})();
