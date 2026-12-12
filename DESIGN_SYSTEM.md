# Design system

## Visual direction
Minimal, text-led, bright canvas, black and gray typography, generous whitespace, and thin horizontal separators. The layout follows the supplied reference: date column on the left; project content on the right; year separators; compact English type pill next to each title.

## Type colors
- Development: `#2563EB`
- Research: `#15803D`
- Proposal: `#7C3AED`
- Idea: `#B7791F`

Keep the same colors in the HTML filter controls, type labels, and README badges. Ensure readable contrast in light and dark modes.

## Layout and interaction
- Header: “구보민 포트폴리오” with the prescribed subtitle.
- Type filters: All, Development, Research, Proposal, Idea. Use native buttons with accessible labels and visible focus.
- Timeline: date at left on wide screens; stack date and project content on narrow screens.
- Each entry shows project title, English type, one-line description, activity/participation, award or authorship when verified, and skills.
- In the GitHub repository README, use a single-column vertical timeline rather than a multi-column table. Put the date first, its English type badge directly below, then the linked project title and details. Separate project entries with thin Markdown horizontal rules. The Pages timeline keeps its date and project information in aligned columns with the type badge beside the title.
- Hide nonmatching items with a simple filter; do not animate.
- Use responsive CSS, semantic headings, reduced-motion-safe defaults, and dark-mode support.
- No decorative dashboard, hero artwork, oversized cards, badges unrelated to type, visitor counters, or animation.

