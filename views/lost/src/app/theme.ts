import { createVuetify, type ThemeDefinition } from "vuetify";
import * as components from "vuetify/components";
import * as directives from "vuetify/directives";
import "@mdi/font/css/materialdesignicons.css";
import "vuetify/styles";

const blackWhiteTheme: ThemeDefinition = {
  dark: false,
  colors: {
    background: "#FFFFFF",
    surface: "#F8F8F8",
    primary: "#000000",
    secondary: "#505050",
    error: "#D4351C",
    info: "#005EA5",
    success: "#00703C",
    warning: "#F47738",
    "on-background": "#0B0C0C",
    "on-surface": "#0B0C0C",
    "on-primary": "#FFFFFF",
    "on-secondary": "#FFFFFF",
  },
};

export const vuetify = createVuetify({
  components,
  directives,
  theme: {
    defaultTheme: "blackWhiteTheme",
    themes: {
      blackWhiteTheme,
    },
  },
  defaults: {
    VBtn: {
      variant: "flat",
      color: "black",
    },
    VCard: {
      variant: "outlined",
    },
    VTextField: {
      variant: "outlined",
      density: "comfortable",
    },
    VSelect: {
      variant: "outlined",
      density: "comfortable",
    },
    VTextarea: {
      variant: "outlined",
      density: "comfortable",
    },
    VAlert: {
      variant: "tonal",
    },
  },
});
