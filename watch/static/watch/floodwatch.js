const toggle = document.querySelector(".nav-toggle");
const nav = document.querySelector("#site-nav");

if (toggle && nav) {
  toggle.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
  });
}

document.querySelectorAll("[data-example]").forEach((button) => {
  button.addEventListener("click", () => {
    const setValue = (id, value) => {
      const field = document.querySelector(`#${id}`);
      if (field) field.value = value;
    };
    setValue("id_latitude", button.dataset.latitude);
    setValue("id_longitude", button.dataset.longitude);
    setValue("id_rain_prev_1d_mm", button.dataset.rain1);
    setValue("id_rain_prev_3d_mm", button.dataset.rain3);
    setValue("id_rain_prev_7d_mm", button.dataset.rain7);
    setValue("id_elevation_m", button.dataset.elevation);
    setValue("id_historical_flood_count", button.dataset.history);
    const observed = document.querySelector("#observed_label");
    if (observed) observed.value = button.dataset.observed || "";
  });
});

const form = document.querySelector(".assess-form");
if (form) {
  form.addEventListener("input", (event) => {
    if (event.target && event.target.matches("input") && event.target.id !== "observed_label") {
      const observed = document.querySelector("#observed_label");
      if (observed && !event.isTrusted) return;
    }
  });
  form.querySelectorAll("input").forEach((input) => {
    if (input.id === "observed_label") return;
    input.addEventListener("input", () => {
      const observed = document.querySelector("#observed_label");
      if (observed) observed.value = "";
    });
  });
}
