'use strict';

const assert = require('assert');
const { computeTco, computeCharge } = require('../public/assets/app.js');

// 1. TCO test: Almaty 20,000 km/year home day tariff vs 11 L/100km AI-95
const tco = computeTco({
  kmYear: 20000,
  kwhPrice: 32.5,
  evCons: 20,
  gasCons: 11,
  gasPrice: 265,
});

assert.ok(tco.evYear > 100000 && tco.evYear < 200000, `Unexpected evYear: ${tco.evYear}`);
assert.ok(tco.gasYear > 650000 && tco.gasYear < 800000, `Unexpected gasYear: ${tco.gasYear}`);
assert.strictEqual(tco.save5y, tco.saveYear * 5);
assert.ok(tco.save5y > 2500000, `Expected >2.5M KZT 5-year savings, got ${tco.save5y}`);
assert.ok(tco.evPerKm < tco.gasPerKm);

// 2. Charging test: 100 kWh battery 20->80% on 7 kW home Wallbox vs 120 kW DC
const homeChg = computeCharge({ batteryKwh: 100, powerKw: 7, fraction: 0.6, tariff: 28 });
const fastChg = computeCharge({ batteryKwh: 100, powerKw: 120, fraction: 0.6, tariff: 110 });

assert.ok(homeChg.minutes > 450 && homeChg.minutes < 650, `Unexpected home charge mins: ${homeChg.minutes}`);
assert.ok(fastChg.minutes >= 25 && fastChg.minutes <= 55, `Unexpected DC charge mins: ${fastChg.minutes}`);
assert.ok(homeChg.costKzt < fastChg.costKzt, 'Home charging must be cheaper than fast DC');

console.log('ALL_CALCULATOR_TESTS_PASSED', { tco, homeChg, fastChg });
