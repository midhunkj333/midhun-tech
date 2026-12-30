import { initTheme } from "./theme.js";
import { initNavigation } from "./navigation.js";
import { initContent } from "./content.js";
import { initConsent } from "./consent.js";

initTheme();
initNavigation();
initContent();
initConsent();

if (document.querySelector("[data-tool]")) import("./tools.js").then((m) => m.initTool());
