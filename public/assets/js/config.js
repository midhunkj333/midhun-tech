/* Site configuration. Edit, then redeploy. Social links are also baked into the HTML,
   so run scripts/build.py after changing them (the GitHub workflow does this for you).
   Empty strings mean "not configured": the site shows a placeholder and never pretends it works. */
export const config = {
  contact: {
    email: "midhunkjayan@outlook.com",
  },
  social: {
    linkedin: "https://www.linkedin.com/in/midhunkjayan/",
    facebook: "https://www.facebook.com/midhunkj333",
    github: "https://github.com/midhunkj333",
    x: "",
    youtube: "",
    instagram: "https://www.instagram.com/midhunkj333/",
  },
  newsletter: {
    endpoint: "",         // Phase 2: HTTPS URL that accepts POST {email}. Add its origin to connect-src in firebase.json.
  },
  analytics: {
    ga4Id: "G-PHZWBKXPC8",
    gtmId: "",            // "GTM-XXXXXXX"
  },
  ads: {
    enabled: false,
    adsenseClient: "",    // "ca-pub-................"
    slots: {              // AdSense slot ID per placement
      "home-banner": "",
      "article-banner": "",
      "article-sidebar": "",
      "between-articles": "",
      "tools": "",
      "footer": "",
    },
  },
};
