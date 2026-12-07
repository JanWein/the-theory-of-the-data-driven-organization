import test from "node:test";
import assert from "node:assert/strict";
import { evaluate, presets } from "../docs/assets/model.mjs";

const near = (value, expected, tolerance = 0.00001) => {
  assert.ok(Math.abs(value - expected) < tolerance, String(value) + " should equal " + expected);
};
const calls = (result, id) => result.observations.find((group) => group.id === id).calls;

test("reproduces the chapter 1 benchmark", () => {
  const result = evaluate(presets.benchmark);
  near(result.gross, 51_200);
  near(result.net, 31_200);
  near(calls(result, "positive"), 2_400);
  near(calls(result, "negative"), 0);
});

test("reproduces both capacity-constrained capstone choices", () => {
  const mesh = evaluate(presets.mesh);
  const ai = evaluate(presets.ai);
  near(mesh.net, 6262.40);
  near(ai.net, 5070.491803);
  near(calls(ai, "positive"), 2100);
  assert.ok(evaluate({ ...presets.ai, capacity: 2200 }).net > mesh.net);
});

test("does not confuse the sign of a label with the value of an action", () => {
  const result = evaluate({ ...presets.benchmark, alpha: 0.10, beta: 0.80, capacity: 10_000 });
  near(calls(result, "positive"), 0);
  near(calls(result, "negative"), 3_400);
  near(result.gross, 49_200);
});

test("shows the cost of unusable service and of unavailable call capacity", () => {
  near(evaluate({ ...presets.benchmark, coverage: 0 }).net, -20_000);
  near(evaluate({ ...presets.benchmark, capacity: 0 }).net, -20_000);
});

test("compares against the best feasible policy without the signal", () => {
  const result = evaluate({ ...presets.benchmark, prior: 0.50, coverage: 0 });
  near(result.gross, 0);
  near(result.net, -20_000);
});
