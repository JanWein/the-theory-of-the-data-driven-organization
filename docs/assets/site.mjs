import { evaluate, presets } from "./model.mjs";

const numbers = new Intl.NumberFormat("en-US", { maximumFractionDigits: 1 });
const money = new Intl.NumberFormat("en-US", {
  style: "currency", currency: "USD", maximumFractionDigits: 0
});
const percentages = new Intl.NumberFormat("en-US", {
  style: "percent", maximumFractionDigits: 1
});
const controls = ["alpha", "beta", "coverage", "capacity"];
const buttons = [...document.querySelectorAll("[data-preset]")];
const byId = (id) => document.getElementById(id);
let base = presets.benchmark;

function render() {
  const settings = { ...base };
  for (const key of controls) {
    const value = Number(byId(key).value);
    settings[key] = value;
    const label = key === "capacity" ? numbers.format(value) : percentages.format(value);
    byId(key + "-readout").value = label;
    byId(key).setAttribute("aria-valuetext", label);
  }

  const { observations, gross, net } = evaluate(settings);
  const netValue = byId("net-value");
  netValue.textContent = money.format(net);
  netValue.dataset.negative = String(net < 0);
  byId("gross-value").textContent = money.format(gross);
  byId("operating-cost").textContent = money.format(settings.systemCost);
  byId("assumptions").textContent = [
    numbers.format(settings.notices) + " notices",
    percentages.format(settings.prior) + " can benefit",
    money.format(settings.benefit) + " benefit",
    money.format(settings.cost) + " call cost",
    money.format(settings.systemCost) + " annual data and operating cost."
  ].join(" · ");

  for (const group of observations) {
    const chance = group.posterior === null ? "—" : percentages.format(group.posterior);
    byId(group.id + "-posterior").textContent = chance;
    byId(group.id + "-calls").textContent = numbers.format(group.calls);
  }
  for (const button of buttons) {
    const preset = presets[button.dataset.preset];
    const active = base === preset && controls.every((key) => settings[key] === preset[key]);
    button.setAttribute("aria-pressed", String(active));
  }
}

for (const key of controls) byId(key).addEventListener("input", render);
for (const button of buttons) {
  button.addEventListener("click", () => {
    base = presets[button.dataset.preset];
    for (const key of controls) byId(key).value = base[key];
    render();
  });
}

render();
