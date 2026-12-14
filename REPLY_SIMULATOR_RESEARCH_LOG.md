
# Reply-Incentive Simulator: Research Log

## Project Overview

The Reply-Incentive Simulator is an interactive research prototype exploring how different platform ranking objectives influence which contributions receive prominent positions in an online discussion.

The project examines how the priorities built into ranking systems can shape the composition of content presented to users.

## Research Questions

- How do different ranking objectives change which contributions receive prominent positions?
- What happens when a platform prioritizes interaction over constructive discussion?
- How might alternative ranking priorities change the prominence of different perspectives?

## Experimental Design

The prototype uses five fictional discussion posts. Each post is assigned three illustrative attributes:

- **Reply volume:** The number of hypothetical replies associated with a post.
- **Attention:** A researcher-assigned score representing hypothetical audience interest, on a scale of 0–100.
- **Constructiveness:** A researcher-assigned score representing the perceived contribution to productive dialogue, on a scale of 0–100.

All posts and attribute values are synthetic. They are designed to demonstrate how different scoring priorities can produce different rankings within the same discussion.

## Ranking Objectives

The simulator compares three simplified ranking approaches:

1. **Engagement-driven:** Emphasizes reply volume (70%), with additional weight given to attention (20%) and constructiveness (10%).
2. **Attention-driven:** Emphasizes attention (80%), with additional weight given to reply volume (10%) and constructiveness (10%).
3. **Constructive dialogue:** Emphasizes constructiveness (70%), with additional weight given to reply volume (15%) and attention (15%).

Reply volume is normalized to a 0–100 scale by dividing each post's reply count by the highest reply count among the five posts and multiplying by 100.

Each objective calculates a weighted composite score. Posts are then ranked from highest to lowest score.

## Preliminary Results

Using the current synthetic discussion and scoring assumptions:

| Ranking objective | First-ranked post | Second-ranked post | Average constructiveness of top two |
|---|---|---|---|
| Engagement-driven | Jordan | Casey | 30.0 |
| Attention-driven | Jordan | Casey | 30.0 |
| Constructive dialogue | Taylor | Alex | 92.5 |

The results illustrate that changing the attributes emphasized by a ranking objective can change which contributions occupy the top-ranked positions.

In this example, the engagement-driven and attention-driven objectives produce the same top two posts, while the constructive-dialogue objective produces a different ranking.

## Preliminary Interpretation

The prototype demonstrates how ranking priorities can influence the ordering of contributions within a fixed discussion.

It also raises questions about how platforms define desirable engagement and whether ranking objectives that emphasize interaction necessarily promote constructive communication.

These results are illustrative rather than empirical. They do not establish how real platform algorithms behave or how actual users would respond to different ranking systems.

## Limitations

- All discussion posts and attribute values are synthetic.
- The attention and constructiveness scores are subjective, researcher-assigned values rather than measured audience behavior or objective measures of dialogue quality.
- Reply volume is used as a simplified proxy for engagement; other forms of interaction, such as likes and shares, are not modeled.
- The prototype uses only five posts and three predetermined ranking objectives.
- The weights are illustrative design choices, not estimates of real platform ranking systems.
- The model does not simulate user behavior, content distribution, or actual audience reach.
- Results should not be generalized to real social media platforms.

## Future Directions

Potential extensions include:

- Testing a larger and more diverse set of discussion contributions.
- Examining how changes in individual scoring weights affect ranking outcomes.
- Exploring alternative measures of constructive communication.
- Investigating trade-offs between engagement, attention, and constructive dialogue.
- Comparing simplified ranking models with documented platform-ranking mechanisms, where appropriate evidence is available.

## Technologies

- JavaScript
- HTML
- CSS
- Git and GitHub

## Project Status

The current version is a functional interactive research prototype using synthetic data to demonstrate how different ranking objectives produce different ordering outcomes. It is an exploratory model, not a validated representation of a real platform algorithm.
