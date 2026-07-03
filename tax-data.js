/**
 * tax-data.js
 * Verified Indian income tax data for capital gains calculations.
 * Compiled and cross-checked against CBDT Notification No. 70/2025 (dated 1 July 2025)
 * and multiple current tax-guide sources, as of July 2026.
 */

// ---------------------------------------------------------------------------
// COST INFLATION INDEX (CII) TABLE
// Base year: FY 2001-02 = 100
// ---------------------------------------------------------------------------
export const CII_TABLE = {
  "2001-02": 100,
  "2002-03": 105,
  "2003-04": 109,
  "2004-05": 113,
  "2005-06": 117,
  "2006-07": 122,
  "2007-08": 129,
  "2008-09": 137,
  "2009-10": 148,
  "2010-11": 167,
  "2011-12": 184,
  "2012-13": 200,
  "2013-14": 220,
  "2014-15": 240,
  "2015-16": 254,
  "2016-17": 264,
  "2017-18": 272,
  "2018-19": 280,
  "2019-20": 289,
  "2020-21": 301,
  "2021-22": 317,
  "2022-23": 331,
  "2023-24": 348,
  "2024-25": 363,
  "2025-26": 376, // CBDT Notification No. 70/2025, dated 1 July 2025
};

// ---------------------------------------------------------------------------
// CAPITAL GAINS TAX RATES — LISTED EQUITY SHARES & EQUITY MUTUAL FUNDS
// ---------------------------------------------------------------------------
export const EQUITY_CAPITAL_GAINS = {
  stcg: {
    rate: 0.20, // 20% flat
    section: "111A",
    holdingPeriodMonths: 12,
  },
  ltcg: {
    rate: 0.125, // 12.5% flat
    exemptionLimit: 125000, 
    indexationAllowed: false,
    section: "112A",
    holdingPeriodMonths: 12,
  },
  grandfatheringCutoffDate: "2018-01-31",
};

// ---------------------------------------------------------------------------
// CAPITAL GAINS TAX — OTHER ASSETS
// ---------------------------------------------------------------------------
export const OTHER_ASSET_CAPITAL_GAINS = {
  ltcgRateNoIndexation: 0.125,
  ltcgRateWithIndexation: 0.20,
  indexationOptionAppliesTo: "land_or_building_acquired_before_2024-07-23",
  stcgTaxedAtSlabRate: true,
  debtFundNote: "Debt mutual fund units acquired on/after 1 April 2023 are taxed at slab rate regardless of holding period (Section 50AA) — LTCG/indexation does not apply to these at all.",
};

// Helper: get CII for a given financial year string, e.g. "2015-16"
export function getCII(financialYear) {
  return CII_TABLE[financialYear];
}

// Helper: compute indexed cost of acquisition
export function getIndexedCost(originalCost, purchaseFY, saleFY) {
  const purchaseCII = CII_TABLE[purchaseFY];
  const saleCII = CII_TABLE[saleFY];
  if (!purchaseCII || !saleCII) return null;
  return originalCost * (saleCII / purchaseCII);
}
