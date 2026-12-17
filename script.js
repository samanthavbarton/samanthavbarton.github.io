
const discussionPosts = [
  {
    id: 1,
    author: "Alex",
    text: "I disagree with this perspective. I think we're overlooking how this issue affects people in different circumstances.",
    replies: 42,
    attention: 85,
    constructive: 90
  },
  {
    id: 2,
    author: "Jordan",
    text: "This is absolutely ridiculous. How can anyone seriously believe this?",
    replies: 95,
    attention: 92,
    constructive: 15
  },
  {
    id: 3,
    author: "Taylor",
    text: "I had a similar experience. Here's what helped me understand the other perspective.",
    replies: 28,
    attention: 70,
    constructive: 95
  },
  {
    id: 4,
    author: "Morgan",
    text: "Interesting point. I hadn't considered that before.",
    replies: 12,
    attention: 35,
    constructive: 75
  },
  {
    id: 5,
    author: "Casey",
    text: "Everyone keeps discussing the same thing, but nobody is addressing the bigger issue.",
    replies: 68,
    attention: 88,
    constructive: 45
  }
]; 


const rankingModes = {
  engagement: {
    name: "Engagement-driven",
    weights: {
      replies: 0.7,
      attention: 0.2,
      constructive: 0.1
    }
  },

  attention: {
    name: "Attention-driven",
    weights: {
      replies: 0.1,
      attention: 0.8,
      constructive: 0.1
    }
  },

  constructive: {
    name: "Constructive dialogue",
    weights: {
      replies: 0.15,
      attention: 0.15,
      constructive: 0.7
    }
  }
};

function rankPosts(mode) {
  const weights = rankingModes[mode].weights;

  // Normalize reply volume to a 0–100 scale.
  const maxReplies = Math.max(...discussionPosts.map(post => post.replies));

  return discussionPosts
    .map(post => {
      const replyScore = (post.replies / maxReplies) * 100;

      const score =
        replyScore * weights.replies +
        post.attention * weights.attention +
        post.constructive * weights.constructive;

      return {
        ...post,
        replyScore: Math.round(replyScore * 10) / 10,
        score: Math.round(score * 10) / 10
      };
    })
    .sort((a, b) => b.score - a.score);
}

function displayRanking(mode) {
  const rankedPosts = rankPosts(mode);
  const resultsContainer = document.getElementById("ranking-results");

  resultsContainer.innerHTML = `
    <h4>${rankingModes[mode].name} Results</h4>
    <p>Posts are displayed from highest to lowest ranking score.</p>

    ${rankedPosts.map((post, index) => `
      
      <div class="ranked-post">
        <p><strong>#${index + 1} · ${post.author}</strong></p>
        <p>${post.text}</p>

        <p class="post-score">
          Ranking score: ${post.score}
        </p>

        <p class="post-details">
          Replies: ${post.replies} |
          Normalized reply score: ${post.replyScore} |
          Attention: ${post.attention} / 100 |
          Constructiveness: ${post.constructive} / 100
        </p>
      </div>

    `).join("")}
  `;

  // Examine the two highest-ranked posts.
  const topPosts = rankedPosts.slice(0, 2);

  // Calculate their average constructiveness score.
  const averageConstructiveness =
    topPosts.reduce((total, post) => total + post.constructive, 0)
    / topPosts.length;

  const visibilityContainer =
    document.getElementById("visibility-comparison");

  visibilityContainer.innerHTML = `
    <h4>Top-Ranked Contributions</h4>

    <p>
      These posts occupy the top two positions under the
      ${rankingModes[mode].name.toLowerCase()} objective:
    </p>

    <ul>
      ${topPosts.map((post, index) => `
        <li>
          <strong>Position ${index + 1}:</strong>
          ${post.author}
        </li>
      `).join("")}
    </ul>

    <p>
      <strong>Average constructiveness of top two ranked posts:</strong>
      ${averageConstructiveness.toFixed(1)} / 100
    </p>
  `;

  document.querySelectorAll(".simulator-controls button").forEach(button => {
    button.classList.toggle("active", button.dataset.mode === mode);
    button.setAttribute("aria-pressed", String(button.dataset.mode === mode));
  });
}

document.querySelectorAll(".simulator-controls button").forEach(button => {
  button.addEventListener("click", () => {
    displayRanking(button.dataset.mode);
  });
});

// Show engagement-driven results when the page first loads.
displayRanking("engagement");

function displayAllModesComparison() {
  const container = document.getElementById("all-modes-comparison");

  const modes = Object.keys(rankingModes);

  container.innerHTML = `
    <h4>Compare Ranking Objectives</h4>

    <p>
      See how the same discussion is ranked under each
      platform objective.
    </p>

    <div class="comparison-grid">
      ${modes.map(mode => {
        const rankedPosts = rankPosts(mode);
        const topPosts = rankedPosts.slice(0, 2);

        const averageConstructiveness =
          topPosts.reduce((total, post) => total + post.constructive, 0)
          / topPosts.length;

        return `
          <div class="mode-summary">
            <h5>${rankingModes[mode].name}</h5>

            <p><strong>Top-ranked contributions:</strong></p>

            <ol>
              ${topPosts.map(post => `
                <li>${post.author}</li>
              `).join("")}
            </ol>

            <p>
              <strong>Average constructiveness:</strong>
              ${averageConstructiveness.toFixed(1)} / 100
            </p>
          </div>
        `;
      }).join("")}
    </div>
  `;
}

displayAllModesComparison();
// --------------------------------
// Switch the same project links between an index and illustrated covers.
(function () {
    const controls = document.getElementById("view-switch");
    const catalogue = document.querySelector(".catalogue");
    if (!controls || !catalogue) return;
    const buttons = controls.querySelectorAll("button");
    buttons.forEach(button => button.addEventListener("click", () => {
        catalogue.dataset.layout = button.dataset.view;
        buttons.forEach(option => option.setAttribute("aria-pressed", String(option === button)));
    }));
    controls.hidden = false;
})();

/* --------------------------------
   Formula Racing photo carousel
-------------------------------- */

document.addEventListener("DOMContentLoaded", function () {

    const gallery = document.querySelector(".racing-gallery");

    if (!gallery) return;

    const slides = gallery.querySelectorAll(".racing-slide");
    const dots = gallery.querySelectorAll(".racing-dot");
    const prevButton = gallery.querySelector(".racing-prev");
    const nextButton = gallery.querySelector(".racing-next");
    const counter = document.getElementById("racing-counter");

    let currentSlide = 0;

    function showSlide(index) {

        currentSlide = (index + slides.length) % slides.length;

        slides.forEach((slide, i) => {
            slide.classList.toggle("active", i === currentSlide);
            slide.setAttribute("aria-hidden", i !== currentSlide);
        });

        dots.forEach((dot, i) => {
            dot.classList.toggle("active", i === currentSlide);
            dot.setAttribute("aria-pressed", i === currentSlide);
        });

        counter.textContent =
            String(currentSlide + 1).padStart(2, "0") +
            " / " +
            String(slides.length).padStart(2, "0");
    }

    /* Previous photograph */

    prevButton.addEventListener("click", function () {
        showSlide(currentSlide - 1);
    });

    /* Next photograph */

    nextButton.addEventListener("click", function () {
        showSlide(currentSlide + 1);
    });

    /* Clickable navigation dots */

    dots.forEach((dot, index) => {
        dot.addEventListener("click", function () {
            showSlide(index);
        });
    });

    /* Keyboard navigation */

    gallery.addEventListener("keydown", function (event) {
        if (event.key === "ArrowLeft") {
            event.preventDefault();
            showSlide(currentSlide - 1);
        }

        if (event.key === "ArrowRight") {
            event.preventDefault();
            showSlide(currentSlide + 1);
        }
    });

    /* Initialize carousel */

    showSlide(0);

});

// --------------------------------
// Interactive Research Constellation
// --------------------------------

(function () {

    const constellation = document.getElementById(
        "research-constellation"
    );

    if (!constellation) return;

    const topics = {

        "algorithmic": {
            number: "01",
            title: "Algorithmic Systems",
            description:
                "How do platform design and ranking incentives shape whose voices are heard, what information becomes visible, and how people exercise agency in digital environments?",
            projects: [
                ["Reply-Incentive Simulator", "#reply-simulator"],
                ["ADHD on TikTok", "#adhd-tiktok"]
            ]
        },

        "human-ai": {
            number: "02",
            title: "Human-AI Interaction",
            description:
                "How can artificial intelligence support human curiosity, learning, creativity, and exploration while preserving individual agency and critical thinking?",
            projects: [
                ["Mental-Health Narrative Mapper", "#mental-health-narrative-mapper"],
                ["AI Research Transparency", "#ai-transparency"]
            ]
        },

        "sensemaking": {
            number: "03",
            title: "Information & Sensemaking",
            description:
                "How can computational methods and interactive visualizations help people discover patterns, explore complex information, and develop understanding without losing important human context?",
            projects: [
                ["Mental-Health Narrative Mapper", "#mental-health-narrative-mapper"]
            ]
        },

        "dialogue": {
            number: "04",
            title: "Constructive Dialogue",
            description:
                "How can digital communication systems encourage meaningful exchanges, listening, and mutual understanding rather than simply maximizing engagement?",
            projects: [
                ["Reply-Incentive Simulator", "#reply-simulator"]
            ]
        },

        "identity": {
            number: "05",
            title: "Identity & Narratives",
            description:
                "How do digital communities and algorithmically mediated environments influence the ways people interpret, communicate, and understand their lived experiences?",
            projects: [
                ["ADHD on TikTok", "#adhd-tiktok"],
                ["Mental-Health Narrative Mapper", "#mental-health-narrative-mapper"]
            ]
        },

        "accessibility": {
            number: "06",
            title: "Neurodiversity & Accessibility",
            description:
                "How can emerging technologies better accommodate diverse cognitive experiences and make participation, learning, information discovery, and communication more accessible?",
            projects: [
                ["ADHD on TikTok", "#adhd-tiktok"]
            ]
        }

    };

    const nodes = constellation.querySelectorAll(
        ".constellation-node"
    );

    const connections = constellation.querySelectorAll(
        ".constellation-connections line"
    );

    const label = document.getElementById(
        "constellation-label"
    );

    const title = document.getElementById(
        "constellation-title"
    );

    const description = document.getElementById(
        "constellation-description"
    );

    const projects = document.getElementById(
        "constellation-projects"
    );

    const resetButton = document.getElementById(
        "constellation-reset"
    );

    let selectedTopic = null;

    // Illuminate connected research interests

    function highlightConnections(topic) {

        connections.forEach(function (line) {

            const connectedTopics =
                line.dataset.nodes.split(" ");

            line.classList.toggle(
                "active",
                connectedTopics.includes(topic)
            );

        });

    }

    // Display selected research interest

    function selectTopic(topic) {

        const information = topics[topic];

        if (!information) return;

        selectedTopic = topic;

        nodes.forEach(function (node) {

            const isSelected =
                node.dataset.topic === topic;

            node.classList.toggle(
                "active",
                isSelected
            );

            node.setAttribute(
                "aria-pressed",
                String(isSelected)
            );

        });

        highlightConnections(topic);

        label.textContent =
            "Research Interest / " + information.number;

        title.textContent = information.title;

        description.textContent =
            information.description;

        projects.replaceChildren();

        const projectLabel =
            document.createElement("span");

        projectLabel.className =
            "constellation-project-label";

        projectLabel.textContent =
            "Related Work";

        projects.appendChild(projectLabel);

        information.projects.forEach(function (project) {

            const target = document.getElementById(
                project[1].slice(1)
            );

            const link = document.createElement(
                target ? "a" : "span"
            );

            link.className =
                "constellation-project-link";

            link.textContent = project[0];

            if (target) {
                link.href = project[1];
            }

            projects.appendChild(link);

        });

        resetButton.hidden = false;

    }

    // Mouse and keyboard interaction

    nodes.forEach(function (node) {

        const topic = node.dataset.topic;

        node.addEventListener("click", function () {
            selectTopic(topic);
        });

        node.addEventListener("mouseenter", function () {
            highlightConnections(topic);
        });

        node.addEventListener("mouseleave", function () {
            highlightConnections(selectedTopic);
        });

        node.addEventListener("focus", function () {
            highlightConnections(topic);
        });

        node.addEventListener("blur", function () {
            highlightConnections(selectedTopic);
        });

        node.addEventListener("keydown", function (event) {

            if (
                event.key === "Enter" ||
                event.key === " "
            ) {

                event.preventDefault();

                selectTopic(topic);

            }

        });

    });

    // Reset constellation

    resetButton.addEventListener("click", function () {

        selectedTopic = null;

        nodes.forEach(function (node) {

            node.classList.remove("active");

            node.setAttribute(
                "aria-pressed",
                "false"
            );

        });

        highlightConnections(null);

        label.textContent =
            "Central Research Theme";

        title.textContent =
            "Human Experiences";

        description.textContent =
            "How do digital technologies shape the ways people communicate, understand themselves, and make sense of the world around them?";

        projects.replaceChildren();

        nodes[0].focus();

        highlightConnections(null);

        resetButton.hidden = true;

    });

})();

// --------------------------------
// Day and Night Mode
// --------------------------------

(function () {

    const themeToggle = document.getElementById("theme-toggle");
    const themeIcon = document.getElementById("theme-icon");
    const themeLabel = document.getElementById("theme-label");

    if (!themeToggle || !themeIcon || !themeLabel) return;

    // Apply the selected theme

    function applyTheme(isNight) {

        document.body.classList.toggle(
            "night-mode",
            isNight
        );

        themeIcon.innerHTML = isNight
            ? '<svg aria-hidden="true" focusable="false" width="1em" height="1em" viewBox="0 0 24 24" style="vertical-align:-.13em" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"><path d="M17 12a5 5 0 1 1-10 0a5 5 0 1 1 10 0M12 1v3m0 16v3M1 12h3m16 0h3M4 4l2 2m12 12 2 2M4 20l2-2M18 6l2-2"/></svg>'
            : '<svg aria-hidden="true" focusable="false" width="1em" height="1em" viewBox="0 0 24 24" style="vertical-align:-.13em" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"><path d="M19 20A10 10 0 1 1 15 2.5A10 10 0 0 0 19 20Z"/></svg>';

        themeLabel.textContent = isNight
            ? "Day mode"
            : "Night mode";

        themeToggle.setAttribute(
            "aria-pressed",
            String(isNight)
        );

        themeToggle.setAttribute(
            "aria-label",
            isNight
                ? "Enable day mode"
                : "Enable night mode"
        );

    }

    // Restore the visitor's saved preference

    let savedTheme = null;

    try {
        savedTheme = localStorage.getItem("portfolio-theme");
    } catch (error) {
        // Theme switching still works without local storage.
    }

    applyTheme(savedTheme === "night");

    // Switch themes when the button is clicked

    themeToggle.addEventListener("click", function () {

        const isNight = !document.body.classList.contains(
            "night-mode"
        );

        applyTheme(isNight);

        try {
            localStorage.setItem(
                "portfolio-theme",
                isNight ? "night" : "day"
            );
        } catch (error) {
            // Continue without saving the preference.
        }

    });

})();

// Compare published aggregate results without loading individual posts.
(function () {
    const explorer = document.getElementById("cluster-explorer");
    if (!explorer) return;
    const method = document.getElementById("cluster-method");
    const original = { name: "Original K-means", smaller: 406, silhouette: "0.0538" };
    const runs = {
        hierarchical: {
            name: "Hierarchical clustering", smaller: 2, silhouette: "0.1110", ari: "−0.0010",
            note: "Only two posts form the smaller group. The silhouette score rises, but the split tells us very little about differences among the other 3,358 posts."
        },
        ablation: {
            name: "Without “mental” and “health”", smaller: 1451, silhouette: "0.0139", ari: "−0.0068",
            note: "Removing the two word features produces more even group sizes. The groups are still weakly separated, and the posts grouped together have changed substantially."
        },
        repeat: {
            ...original, name: "Same settings", ari: "1.0000",
            note: "Repeating the original analysis reproduced the same groups. Switch to another experiment to see how sensitive that result is to the method."
        }
    };

    function draw(id, run) {
        const total = 3360;
        const larger = total - run.smaller;
        const count = n => n.toLocaleString("en-US") + " (" + (100 * n / total).toFixed(2) + "%)";
        // The labels report exact counts even when a segment is narrower than one pixel.
        document.getElementById(id).innerHTML = `
            <div class="split-row"><strong>${run.name}</strong><span>Silhouette ${run.silhouette}</span></div>
            <div class="split-bar" aria-hidden="true"><span style="width:${100 * larger / total}%"></span></div>
            <div class="split-counts"><span>Larger · ${count(larger)}</span><span>Smaller · ${count(run.smaller)}</span></div>`;
    }

    function update() {
        const run = runs[method.value];
        draw("cluster-comparison", run);
        document.getElementById("cluster-reading").textContent =
            "Agreement with original (ARI) " + run.ari + ". " + run.note;
    }

    draw("cluster-reference", original);
    method.addEventListener("change", update);
    update();
    explorer.hidden = false;
})();

// A sorting analogy using every combination once. No post data is used here.
(function () {
    const demo = document.getElementById("sorting-demo");
    if (!demo) return;
    const board = demo.querySelector(".sort-board");
    const status = demo.querySelector(".sort-message");
    const buttons = demo.querySelectorAll("button[data-rule]");
    const pieces = [
        ["Blue", "circle", "small"], ["Green", "square", "large"],
        ["Purple", "circle", "large"], ["Blue", "square", "small"],
        ["Purple", "square", "large"], ["Green", "circle", "small"],
        ["Blue", "circle", "large"], ["Purple", "square", "small"],
        ["Green", "square", "small"], ["Purple", "circle", "small"],
        ["Blue", "square", "large"], ["Green", "circle", "large"]
    ].map(([color, shape, size]) => ({ color, shape, size, mixed: "All pieces" }));
    const messages = {
        mixed: "What makes two pieces belong together?",
        color: "The two blue circles go together, even though one is bigger.",
        shape: "All six circles go together, whatever their color.",
        size: "Now the two blue circles are in different groups."
    };
    const labels = { small: "Small", large: "Large", circle: "Circles", square: "Squares",
        Blue: "Blue · dots", Green: "Green · stripes", Purple: "Purple · solid" };

    // Keep each piece's identity as it moves between groups.
    const tiles = pieces.map(piece => {
        const tile = document.createElement("span");
        tile.className = ["sort-piece", piece.color.toLowerCase(), piece.shape, piece.size].join(" ");
        piece.tile = tile;
        return tile;
    });
    const motion = window.matchMedia("(prefers-reduced-motion: no-preference)");
    let activeRule;
    let flights = [];
    function stopFlights() {
        flights.forEach(animation => animation.cancel());
        flights = [];
    }
    motion.addEventListener?.("change", stopFlights);

    function sort(rule) {
        if (activeRule === rule) return;
        // Read interpolated positions before cancelling an interrupted move.
        const before = activeRule && motion.matches && tiles[0].animate
            ? tiles.map(tile => tile.getBoundingClientRect()) : null;
        stopFlights();
        activeRule = rule;
        const keys = [...new Set(pieces.map(piece => piece[rule]))];
        board.replaceChildren();
        board.dataset.groups = keys.length;
        for (const key of keys) {
            const group = pieces.filter(piece => piece[rule] === key);
            // Line up matching pieces across the small/large and circle/square groups.
            if (rule !== "mixed") {
                group.sort((a, b) => a.size.localeCompare(b.size) ||
                    a.shape.localeCompare(b.shape) || a.color.localeCompare(b.color));
            }
            const title = (labels[key] || key) + " (" + group.length + ")";
            const card = document.createElement("div");
            const heading = document.createElement("strong");
            heading.hidden = rule === "mixed";
            heading.textContent = heading.hidden ? "" : title;
            const row = document.createElement("div");
            row.className = "sort-pieces";
            row.setAttribute("role", "img");
            row.setAttribute("aria-label", group.map(p => p.size + " " + p.color.toLowerCase() + " " + p.shape).join(", "));
            row.append(...group.map(piece => piece.tile));
            card.append(heading, row);
            board.append(card);
        }
        buttons.forEach(button => {
            if (button.dataset.rule !== "mixed") {
                button.setAttribute("aria-pressed", String(button.dataset.rule === rule));
            }
        });
        status.textContent = messages[rule];
        if (!before) return;
        const after = tiles.map(tile => tile.getBoundingClientRect());
        tiles.forEach((tile, i) => {
            const x = before[i].left - after[i].left;
            const y = before[i].top - after[i].top;
            if (!x && !y) return;
            flights.push(tile.animate([
                { transform: `translate(${x}px, ${y}px)`, zIndex: 2 },
                { transform: "translate(0, 0)", zIndex: 2 }
            ], { duration: 540, easing: "cubic-bezier(.35, 0, .2, 1)" }));
        });
    }
    buttons.forEach(button => button.addEventListener("click", () => sort(button.dataset.rule)));
    sort("mixed");
    demo.hidden = false;
})();

// Type the name once, keeping both lines in the layout from the first frame.
(function () {
    const heading = document.querySelector(".hero h1");
    const motion = window.matchMedia("(prefers-reduced-motion: reduce)");
    if (!heading || motion.matches) return;
    const words = Array.from(heading.childNodes).filter(node =>
        node.nodeType === 3 && node.textContent.trim()
    );
    if (!words.length) return;

    const typingSpeed = 160;
    const original = Array.from(heading.childNodes);
    heading.setAttribute("aria-label", words.map(node => node.textContent.trim()).join(" "));
    const letters = [];
    for (const word of words) {
        const line = document.createElement("span");
        line.setAttribute("aria-hidden", "true");
        for (const character of word.textContent.trim()) {
            const letter = document.createElement("span");
            letter.textContent = character;
            letter.style.visibility = "hidden";
            line.append(letter);
            letters.push(letter);
        }
        word.replaceWith(line);
    }

    const cursor = document.createElement("span");
    cursor.setAttribute("aria-hidden", "true");
    cursor.style.cssText = "position:absolute;top:.12em;width:2px;height:.82em;background:currentColor;pointer-events:none";
    const blink = setInterval(() => {
        cursor.style.opacity = cursor.style.opacity === "0" ? "1" : "0";
    }, 300);
    let index = 0;
    let timer;
    function finish() {
        clearTimeout(timer);
        clearInterval(blink);
        heading.replaceChildren(...original);
        motion.removeEventListener?.("change", finish);
    }
    function type() {
        const letter = letters[index++];
        letter.style.visibility = "visible";
        letter.style.position = "relative";
        cursor.style.left = "calc(100% + .08em)";
        letter.append(cursor);
        timer = index === letters.length ? setTimeout(finish, 400) : setTimeout(type, typingSpeed);
    }
    motion.addEventListener?.("change", finish);
    timer = setTimeout(type, 200);
})();
