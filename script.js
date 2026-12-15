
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
// Subtle scroll reveal
// --------------------------------

document.addEventListener("DOMContentLoaded", () => {
    const revealElements = document.querySelectorAll(
        ".header, .site-nav, #research, #mental-health-narrative-mapper"
    );

    revealElements.forEach(element => {
        element.classList.add("reveal");
    });

    const observer = new IntersectionObserver(entries => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add("visible");
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.12
    });

    revealElements.forEach(element => {
        observer.observe(element);
    });
});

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
// Name typewriter animation
// --------------------------------

(function () {
    const nameElement = document.getElementById("animated-name");

    if (!nameElement) return;

    const reducedMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    ).matches;

    if (reducedMotion) return;

    const fullName = nameElement.textContent.trim();
    const typingSpeed = 165;

    let letterIndex = 0;

    nameElement.setAttribute("aria-label", fullName);
    nameElement.style.minHeight = nameElement.offsetHeight + "px";
    nameElement.textContent = "";
    nameElement.classList.add("is-typing");

    function typeName() {
        if (letterIndex < fullName.length) {
            nameElement.textContent += fullName.charAt(letterIndex);
            letterIndex++;

            setTimeout(typeName, typingSpeed);
        } else {
            setTimeout(function () {
                nameElement.classList.remove("is-typing");
                nameElement.style.minHeight = "";
            }, 400);
        }
    }

    setTimeout(typeName, 200);
})();
