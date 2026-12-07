const common = {
  notices: 10_000,
  prior: 0.20,
  cost: 12
};

export const presets = Object.freeze({
  benchmark: Object.freeze({
    ...common, benefit: 50, alpha: 0.80, beta: 0.10, coverage: 1,
    capacity: 2_400, systemCost: 20_000
  }),
  mesh: Object.freeze({
    ...common, benefit: 36, alpha: 0.80, beta: 0.08, coverage: 0.92,
    capacity: 2_100, systemCost: 22_000
  }),
  ai: Object.freeze({
    ...common, benefit: 36, alpha: 0.90, beta: 0.08, coverage: 0.92,
    capacity: 2_100, systemCost: 25_500
  })
});

export function evaluate({ notices, prior, benefit, cost, alpha, beta, coverage, capacity, systemCost }) {
  const available = notices * coverage;
  const positiveTrue = prior * alpha;
  const positiveFalse = (1 - prior) * beta;
  const negativeTrue = prior * (1 - alpha);
  const negativeFalse = (1 - prior) * (1 - beta);

  function observation(id, mass, posterior) {
    return {
      id,
      opportunities: mass,
      posterior,
      valuePerCall: posterior === null ? 0 : benefit * posterior - cost,
      calls: 0
    };
  }

  function usableObservation(id, trueMass, falseMass) {
    const total = trueMass + falseMass;
    return observation(id, available * total, available && total ? trueMass / total : null);
  }

  const observations = [
    usableObservation("positive", positiveTrue, positiveFalse),
    usableObservation("negative", negativeTrue, negativeFalse),
    observation("missing", notices - available, available < notices ? prior : null)
  ];
  const ranked = [...observations].sort((a, b) => b.valuePerCall - a.valuePerCall);
  let remaining = Math.min(notices, capacity);
  let actionValue = 0;
  for (const group of ranked) {
    if (group.valuePerCall <= 0 || remaining <= 0) break;
    group.calls = Math.min(group.opportunities, remaining);
    remaining -= group.calls;
    actionValue += group.calls * group.valuePerCall;
  }

  const baseline = Math.max(0, prior * benefit - cost) * Math.min(notices, capacity);
  const gross = actionValue - baseline;
  return { observations, gross, net: gross - systemCost };
}
