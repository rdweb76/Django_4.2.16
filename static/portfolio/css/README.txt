Portfolio CSS split

Copy these 8 CSS files into:
static/portfolio/css/

Recommended load order in base.html, after any existing theme/base stylesheet:
1. effects.css
2. hero.css
3. about.css
4. skills.css
5. projects.css
6. contact.css
7. footer.css
8. responsive.css

Use Django static tags for each stylesheet. Example:
<link rel="stylesheet" href="{% static 'portfolio/css/effects.css' %}">
(repeat with each filename in the order above)

Notes:
- Keep your existing base.css theme stylesheet if it contains shared variables such as --text-color,
  --accent-color, --secondary-text, --border-color, --header-bg, and --hover-bg.
- Skills are set to 6 columns on desktop, 4 on tablet, and 2 on mobile.
- Skill card width is 100px and skill icon background is transparent.
- Existing section styles are separated; responsive rules are grouped in responsive.css.
