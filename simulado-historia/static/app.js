let content;
let activeChapterId = "01";

const nav = document.querySelector("#chapterNav");
const chapterView = document.querySelector("#chapterView");
const quizForm = document.querySelector("#quizForm");
const resultView = document.querySelector("#resultView");
const scoreCard = document.querySelector("#scoreCard strong");

const normalize = (value) =>
  (value || "")
    .toString()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .trim();

function keywordScore(answer, keywords) {
  const normalizedAnswer = normalize(answer);
  if (!normalizedAnswer) return 0;
  const hits = keywords.filter((keyword) => normalizedAnswer.includes(normalize(keyword))).length;
  return Math.min(1, hits / Math.max(3, Math.ceil(keywords.length * 0.6)));
}

function renderNav() {
  nav.innerHTML = content.chapters
    .map(
      (chapter) => `
        <button class="chapter-btn ${chapter.id === activeChapterId ? "active" : ""}" data-chapter="${chapter.id}">
          Capitulo ${chapter.id}
          <small>${chapter.available ? chapter.title : "conteudo pendente"}</small>
        </button>
      `
    )
    .join("");

  nav.querySelectorAll("button").forEach((button) => {
    button.addEventListener("click", () => {
      activeChapterId = button.dataset.chapter;
      scoreCard.textContent = "--";
      resultView.classList.add("hidden");
      render();
    });
  });
}

function renderChapter(chapter) {
  const concepts = chapter.concepts
    .map(
      (concept) => `
        <div class="concept">
          <strong>${concept.term}</strong>
          <span>${concept.text}</span>
        </div>
      `
    )
    .join("");

  const studyGuide = chapter.study_guide?.length
    ? `
      <section class="study-guide">
        <h3>Guia de estudo para responder o simulado</h3>
        <div class="guide-grid">
          ${chapter.study_guide
            .map(
              (section) => `
                <article class="guide-block">
                  <strong>${section.title}</strong>
                  <ul>
                    ${section.items.map((item) => `<li>${item}</li>`).join("")}
                  </ul>
                </article>
              `
            )
            .join("")}
        </div>
      </section>
    `
    : "";

  const images = chapter.images.length
    ? `
      <section class="panel">
        <h2>Material original</h2>
        <div class="image-strip">
          ${chapter.images
            .map(
              (image) => `
                <a href="/material/${image}" target="_blank" rel="noreferrer">
                  <img src="/material/${image}" alt="Pagina do capitulo ${chapter.id}" />
                </a>
              `
            )
            .join("")}
        </div>
      </section>
    `
    : "";

  chapterView.innerHTML = `
    <section class="panel ${chapter.available ? "" : "notice"}">
      <div class="chapter-head">
        <div>
          <span class="badge">Capitulo ${chapter.id}</span>
          <h2>${chapter.title}</h2>
        </div>
      </div>
      ${studyGuide}
      <h3>Resumo do capitulo</h3>
      <p>${chapter.summary}</p>
      <h3>Principais conceitos</h3>
      <div class="concept-grid">${concepts}</div>
    </section>
    ${images}
  `;
}

function renderQuiz(chapter) {
  if (!chapter.available) {
    quizForm.innerHTML = "";
    return;
  }

  quizForm.innerHTML = `
    <section class="panel">
      <h2>Simulado</h2>
      <p>Este capitulo tem ${chapter.questions.length} questoes. As dissertativas sao corrigidas por palavras-chave do conteudo. Ao final, a nota e calculada de 0 a 10 e o gabarito aparece junto com acertos e erros.</p>
    </section>
    ${chapter.questions.map(renderQuestion).join("")}
    <div class="actions">
      <button class="primary" type="submit">Corrigir simulado</button>
      <button class="secondary" type="button" id="clearBtn">Limpar respostas</button>
    </div>
  `;

  document.querySelector("#clearBtn").addEventListener("click", () => {
    quizForm.reset();
    scoreCard.textContent = "--";
    resultView.classList.add("hidden");
  });
}

function renderQuestion(question, index) {
  if (question.type === "discursive") {
    return `
      <article class="question">
        <h3>${index + 1}. ${question.prompt}</h3>
        <textarea name="${question.id}" placeholder="Escreva sua resposta aqui"></textarea>
      </article>
    `;
  }

  return `
    <article class="question">
      <h3>${index + 1}. ${question.prompt}</h3>
      <div class="options">
        ${question.options
          .map(
            (option) => `
              <label class="option">
                <input type="radio" name="${question.id}" value="${option}" />
                <span>${option}</span>
              </label>
            `
          )
          .join("")}
      </div>
    </article>
  `;
}

function grade(chapter, formData) {
  const results = chapter.questions.map((question) => {
    const given = formData.get(question.id) || "";
    let score = 0;
    let correct = false;

    if (question.type === "multiple") {
      correct = normalize(given) === normalize(question.answer);
      score = correct ? 1 : 0;
    } else {
      score = keywordScore(given, question.keywords);
      correct = score >= 0.6;
    }

    return {
      question,
      given,
      score,
      correct,
    };
  });

  const total = results.reduce((sum, item) => sum + item.score, 0);
  const gradeValue = chapter.questions.length ? (total / chapter.questions.length) * 10 : 0;
  return { results, gradeValue };
}

function renderResults(graded) {
  scoreCard.textContent = graded.gradeValue.toFixed(1);
  const correctCount = graded.results.filter((item) => item.correct).length;
  const wrongCount = graded.results.length - correctCount;

  resultView.classList.remove("hidden");
  resultView.innerHTML = `
    <section class="panel">
      <h2>Resultado</h2>
      <p><strong>Nota final:</strong> ${graded.gradeValue.toFixed(1)} de 10</p>
      <p><span class="correct">Acertos: ${correctCount}</span> | <span class="wrong">Erros ou parciais: ${wrongCount}</span></p>
      ${graded.results
        .map(
          (item, index) => `
            <div class="result-item">
              <p><strong>${index + 1}. ${item.question.prompt}</strong></p>
              <p class="${item.correct ? "correct" : "wrong"}">${item.correct ? "Acertou" : "Errou ou ficou incompleta"} - ${Math.round(item.score * 100)}%</p>
              <p><strong>Sua resposta:</strong> ${item.given || "sem resposta"}</p>
              <p><strong>Resposta correta:</strong> ${item.question.answer}</p>
            </div>
          `
        )
        .join("")}
    </section>
  `;
  resultView.scrollIntoView({ behavior: "smooth", block: "start" });
}

function render() {
  const chapter = content.chapters.find((item) => item.id === activeChapterId);
  renderNav();
  renderChapter(chapter);
  renderQuiz(chapter);
}

quizForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const chapter = content.chapters.find((item) => item.id === activeChapterId);
  renderResults(grade(chapter, new FormData(quizForm)));
});

fetch("/api/content")
  .then((response) => response.json())
  .then((data) => {
    content = data;
    render();
  });
