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
- In the GitHub repository README timeline, place the English type badge in the left date cell directly below the date. Keep the title and project details in the right cell. The Pages timeline keeps its type badge beside the title.
- Hide nonmatching items with a simple filter; do not animate.
- Use responsive CSS, semantic headings, reduced-motion-safe defaults, and dark-mode support.
- No decorative dashboard, hero artwork, oversized cards, badges unrelated to type, visitor counters, or animation.

