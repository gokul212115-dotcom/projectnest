/* frontend/js/config.js
   ────────────────────────────────────────────────────────────────
   SINGLE SOURCE OF TRUTH for the whole site.
   Edit values here → reload any page → every page updates.
   ────────────────────────────────────────────────────────────────
*/

window.BUSINESS = {

  /* ── Identity ─────────────────────────────────────────────── */
  name:     "ProjectNest",
  tagline:  "Project development, done properly",
  headline: "From idea to working project.",
  intro:
    "ProjectNest turns your idea into working software — mini projects, full " +
    "projects, web apps and documentation, built with clean code and honest support.",

  /* ── About page ───────────────────────────────────────────── */
  story:
    "ProjectNest started as a home-based studio helping students and small " +
    "businesses turn their ideas into working software. What began with a few " +
    "mini projects for friends grew into a full project development service — " +
    "web apps, mobile builds, databases and complete documentation.\n\n" +
    "We still work the same way: one project at a time, direct communication, " +
    "and code that actually runs after delivery.",
  mission:
    "To make project development simple, affordable and genuinely useful — " +
    "delivering working code, clear documentation and honest support.",

  /* ── Contact details ──────────────────────────────────────── */
  phone:     "+91 95009 41339",
  phoneHref: "+919500941339",
  email:     "",                                   // blank → email row is hidden
  address:   "Home-based studio\nRemote-first, on-site by appointment",
  hours:     "Mon – Sun, 8:00 AM – 4:00 PM",

  /* ── Socials ("" hides that link) ─────────────────────────── */
  socials: {
    instagram: "",
    facebook:  "",
    x:         ""
  },

  /* ── Homepage stat strip ──────────────────────────────────── */
  stats: [
    { value: "100+", label: "Projects delivered" },
    { value: "10+",  label: "Tech stacks" },
    { value: "24h",  label: "Average reply time" }
  ],

  /* ── What we produce ──────────────────────────────────────── */
  services: [
    {
      slug: "mini-project",
      title: "Mini Project",
      description:
        "A compact, working project with clean source code, setup guide and a short report — ideal for academic submissions.",
      price: "From ₹4,500",
      duration: "2–3 weeks",
      featured: true
    },
    {
      slug: "full-project",
      title: "Full Project",
      description:
        "End-to-end project with complete documentation, report, presentation slides and viva / demo support.",
      price: "From ₹9,500",
      duration: "4–6 weeks",
      featured: true
    },
    {
      slug: "web-app",
      title: "Web Application",
      description:
        "Responsive web apps built with Django, React or plain HTML / CSS / JS — dashboards, portals and small business sites.",
      price: "From ₹12,000",
      duration: "3–5 weeks",
      featured: true
    },
    {
      slug: "mobile-app",
      title: "Mobile App",
      description:
        "Cross-platform Android / iOS apps with clean UI, offline support and optional backend integration.",
      price: "From ₹15,000",
      duration: "4–8 weeks",
      featured: false
    },
    {
      slug: "backend",
      title: "Database & Backend",
      description:
        "Database design, APIs and server-side logic — MySQL, PostgreSQL, SQLite, Firebase or REST.",
      price: "From ₹6,500",
      duration: "1–3 weeks",
      featured: false
    },
    {
      slug: "documentation",
      title: "Documentation & Report",
      description:
        "Project report, synopsis, user manual, diagrams and presentation slides — ready to submit.",
      price: "From ₹1,500",
      duration: "2–5 days",
      featured: false
    }
  ],

  /* ── Booking page "Good to know" list ─────────────────────── */
  bookingNotes: [
    "50% advance to start, balance on delivery.",
    "All projects include source code, setup guide and README.",
    "Free revisions within 7 days of delivery.",
    "Viva / demo support included on request."
  ]
};