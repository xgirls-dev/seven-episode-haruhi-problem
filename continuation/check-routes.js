"use strict";

// Search simple supplementary paths in the order-six de Bruijn graph.
// Usage: node check-routes.js CATALOGUE MAX_NEW_ARCS [MIN_SCORE]
//        [--rings|--require-contact|--require-contact76 WORD] [--all-rotations]
const fs = require("node:fs");

const stateCount = 7 ** 6;
const suffixModulus = 7 ** 5;
const allLetters = (1 << 7) - 1;
const impossible = -30000;
const words = fs.readFileSync(process.argv[2], "utf8").trim().split(/\s+/);
const allowance = Number(process.argv[3]);
const minScore = Number(process.argv[4] ?? 24);
const flags = process.argv.slice(5);
const ringArgument = flags.indexOf("--require-contact76");
const ring76 = ringArgument >= 0 ? flags[ringArgument + 1] : null;
const requireContact = Boolean(ring76) || flags.includes("--require-contact");
const countRings = requireContact || flags.includes("--rings");
const allRotations = flags.includes("--all-rotations");
if (!Number.isInteger(allowance) || allowance < 0 || !Number.isInteger(minScore)) {
    throw new Error("Expected a nonnegative arc allowance and an integer score");
}

function stateCode(word, start = 0) {
    let code = 0;
    for (let i = start; i < start + 6; ++i) {
        code = 7 * code + Number(word[i]) - 1;
    }
    return code;
}

const rotationClass = new Int16Array(stateCount).fill(-1);
const classWord = [];
let classCount = 0;
function assignClasses(prefix, rest) {
    if (rest.length === 0) {
        const cycle = prefix + prefix;
        for (let i = 0; i < 7; ++i) {
            const state = stateCode(cycle, i);
            if (rotationClass[state] >= 0) throw new Error("Duplicate state");
            rotationClass[state] = classCount;
        }
        classWord[classCount++] = prefix;
        return;
    }
    for (let i = 0; i < rest.length; ++i) {
        assignClasses(prefix + rest[i], rest.slice(0, i) + rest.slice(i + 1));
    }
}
assignClasses("1", "234567");
if (classCount !== 720) throw new Error("Expected 720 rotation classes");

const reference = new Uint8Array(stateCount);
for (const word of words) {
    if (!/^[1-7]{5905}$/.test(word) || !word.startsWith("1234567")) {
        throw new Error("Expected a normalized 5905-play catalogue");
    }
    const requiredSeen = new Set();
    for (let i = 0; i + 7 <= word.length; ++i) {
        const edge = word.slice(i, i + 7);
        if (new Set(edge).size === 7 && !requiredSeen.has(edge)) {
            requiredSeen.add(edge);
        } else {
            reference[stateCode(edge)] |= 1 << (Number(edge[6]) - 1);
        }
    }
    if (requiredSeen.size !== 5040) throw new Error("Incomplete catalogue word");
}
if (allRotations) {
    for (let state = 0; state < stateCount; ++state) {
        if (rotationClass[state] >= 0) reference[state] |= 1 << Math.floor(state / suffixModulus);
    }
}

const used = new Uint8Array(stateCount);
const seenClass = new Uint16Array(classCount);
const successorBase = Uint32Array.from(
    {length: stateCount}, (_, state) => (state % suffixModulus) * 7
);
const digitOfBit = new Int8Array(128);
for (let digit = 0; digit < 7; ++digit) digitOfBit[1 << digit] = digit;

// A path can meet a fresh period-35 ring at a repeated state only if that
// state and its two neighbours in each direction are all repeated states.
// Consecutive possible contacts have the same five-letter cyclic core.
// Thus a run of b repeated states can earn at most
// 5 * max(0, floor((b - 3) / 2)). Charge at lengths 5, 7, 9, ...
const phaseCount = ring76 ? 9 : countRings ? 7 : 1;
function nextPhase(phase, cls) {
    if (!countRings || cls >= 0) return 0;
    if (ring76) return phase === 8 ? 6 : phase + 1;
    return phase === 6 ? 5 : phase + 1;
}
function bonus(phase) {
    if (ring76) {
        if (phase === 3 || phase === 4 || phase === 7) return 4;
        if (phase === 5 || phase === 8) return 1;
        return 0;
    }
    return phase === 5 ? 5 : 0;
}

// potential[k][s] bounds the score gain after reaching s with k new moves left.
// Within each stretch of reference moves, count classes exactly. At each new
// move, forget earlier visits and give the new state full credit. Forgetting
// cannot reduce the score of a subsequent stretch.
const potential = [];
const contactPotential = [];
function makePotential(k, mustContact) {
    const stop = new Int16Array(stateCount * phaseCount).fill(impossible);
    for (let state = 0; state < stateCount; ++state) {
        const good = rotationClass[state] >= 0;
        for (let phase = countRings && !good ? 1 : 0;
            phase < (good ? 1 : phaseCount); ++phase) {
            const index = state * phaseCount + phase;
            if (good && !mustContact) stop[index] = 0;
            if (k === 0) continue;
            let moves = allLetters ^ reference[state];
            while (moves) {
                const bit = moves & -moves;
                moves ^= bit;
                const next = successorBase[state] + digitOfBit[bit];
                const phaseAfter = nextPhase(phase, rotationClass[next]);
                const useContact = mustContact && bonus(phaseAfter) === 0;
                const table = useContact ? contactPotential : potential;
                const future = table[k - 1][next * phaseCount + phaseAfter];
                if (future === impossible) continue;
                const gain = rotationClass[next] < 0 ? -5 : 1;
                stop[index] = Math.max(stop[index], future + gain + bonus(phaseAfter));
            }
        }
    }

    function catalogueTail(state, phase, score, best, needsContact) {
        used[state] = 1;
        if (mustContact && !needsContact) {
            used[state] = 0;
            return Math.max(best, score + potential[k][state * phaseCount + phase]);
        }
        const stopScore = stop[state * phaseCount + phase];
        if (stopScore !== impossible) {
            best = Math.max(best, score + stopScore);
        }
        let moves = reference[state];
        while (moves) {
            const bit = moves & -moves;
            moves ^= bit;
            const next = successorBase[state] + digitOfBit[bit];
            if (used[next]) continue;
            const cls = rotationClass[next];
            const gain = cls >= 0 && !seenClass[cls] ? 1 : -5;
            const phaseAfter = nextPhase(phase, cls);
            if (cls >= 0) ++seenClass[cls];
            const credit = bonus(phaseAfter);
            best = catalogueTail(next, phaseAfter, score + gain + credit, best, needsContact && !credit);
            if (cls >= 0) --seenClass[cls];
        }
        used[state] = 0;
        return best;
    }

    const bound = new Int16Array(stateCount * phaseCount).fill(impossible);
    for (let state = 0; state < stateCount; ++state) {
        const cls = rotationClass[state];
        if (cls >= 0) ++seenClass[cls];
        for (let phase = countRings && cls < 0 ? 1 : 0;
            phase < (cls >= 0 ? 1 : phaseCount); ++phase) {
            bound[state * phaseCount + phase] = catalogueTail(state, phase, 0, impossible, mustContact);
        }
        if (cls >= 0) --seenClass[cls];
    }
    return bound;
}
for (let k = 0; k <= allowance; ++k) {
    const bound = makePotential(k, false);
    potential.push(bound);
    if (requireContact) contactPotential.push(makePotential(k, true));
    console.error(JSON.stringify({
        allowance: k,
        startUpperBound: bound[stateCode("123456") * phaseCount],
        contactUpperBound: requireContact ? contactPotential[k][stateCode("123456") * phaseCount] : null,
    }));
}

function coreKey(five) {
    const i = five.indexOf(Math.min(...five));
    return five.slice(i).concat(five.slice(0, i)).join("");
}

const projections = countRings ? classWord.map(word => {
    const keys = [];
    for (let i = 0; i < 7; ++i) {
        for (let j = i + 1; j < 7; ++j) {
            keys.push(coreKey([...word].map(Number).filter((_, index) => index !== i && index !== j)));
        }
    }
    return keys;
}) : [];

const extraRing = ring76 ? (() => {
    if (!/^[1-7]{76}$/.test(ring76)) throw new Error("Expected the period-76 spelling");
    const doubled = ring76 + ring76;
    const states = Array.from({length: 76}, (_, i) => doubled.slice(i, i + 6));
    const good = states.filter(s => rotationClass[stateCode(s)] >= 0);
    const repeated = states.filter(s => rotationClass[stateCode(s)] < 0);
    return {good, repeated};
})() : null;

function freshExtraRing(state) {
    if (!extraRing) return false;
    for (const source of extraRing.repeated) {
        const rename = [];
        for (let j = 0; j < 5; ++j) rename[Number(source[j])] = Number(state[j]);
        const sourceMissing = [];
        const targetMissing = [];
        for (let digit = 1; digit <= 7; ++digit) {
            if (rename[digit] === undefined) sourceMissing.push(digit);
            if (!state.includes(String(digit))) targetMissing.push(digit);
        }
        for (let swap = 0; swap < 2; ++swap) {
            rename[sourceMissing[0]] = targetMissing[swap];
            rename[sourceMissing[1]] = targetMissing[1 - swap];
            let fresh = true;
            for (const symbolState of extraRing.good) {
                let candidateState = 0;
                for (const digit of symbolState) candidateState = 7 * candidateState + rename[digit] - 1;
                if (seenClass[rotationClass[candidateState]]) {
                    fresh = false;
                    break;
                }
            }
            if (fresh) return true;
        }
    }
    return false;
}

function freshContactBonus(word) {
    const contacts = new Map();
    const possibleExtra = new Map();
    for (let i = 0; i + 6 <= word.length; ++i) {
        if (word[i] !== word[i + 5]) continue;
        const prefix = [...word.slice(i, i + 5)].map(Number);
        if (new Set(prefix).size !== 5) continue;
        const key = coreKey(prefix);
        contacts.set(key, 5);
        if (extraRing) {
            const states = possibleExtra.get(key) ?? [];
            states.push(word.slice(i, i + 6));
            possibleExtra.set(key, states);
        }
    }
    for (let cls = 0; cls < classCount; ++cls) {
        if (seenClass[cls]) {
            for (const key of projections[cls]) contacts.delete(key);
        }
    }
    for (const [key, states] of possibleExtra) {
        if (!contacts.has(key) && states.some(freshExtraRing)) contacts.set(key, 4);
    }
    let total = 0;
    for (const credit of contacts.values()) total += credit;
    return total;
}

const start = stateCode("123456");
const route = new Uint8Array(858);
const hits = new Array(allowance + 1).fill(0);
const optimisticHits = new Array(allowance + 1).fill(0);
const nodes = new Array(allowance + 1).fill(0);
const best = new Array(allowance + 1).fill(null);
let classes = 1;
function tailScore(remaining, state, phase, accumulatedBonus) {
    const table = requireContact && accumulatedBonus === 0 ? contactPotential : potential;
    return table[remaining][state * phaseCount + phase];
}

function search(state, depth, score, accumulatedBonus, phase, remaining) {
    const spent = allowance - remaining;
    ++nodes[spent];
    if (score + accumulatedBonus + tailScore(remaining, state, phase, accumulatedBonus) < minScore) return;

    used[state] = 1;
    if (rotationClass[state] >= 0 && score + accumulatedBonus >= minScore &&
        (!requireContact || accumulatedBonus > 0)) {
        ++optimisticHits[spent];
        const word = "123456" + Array.from(route.subarray(0, depth), d => d + 1).join("");
        const contactBonus = countRings && accumulatedBonus ? freshContactBonus(word) : 0;
        const total = score + contactBonus;
        if (total >= minScore) {
            ++hits[spent];
            if (best[spent] === null || total > best[spent]) {
                best[spent] = total;
                console.log(JSON.stringify({spent, depth, score, contactBonus, classes, word}));
            }
        }
    }
    if (depth < 858) {
        let moves = remaining ? allLetters : reference[state];
        while (moves) {
            const bit = moves & -moves;
            moves ^= bit;
            const digit = digitOfBit[bit];
            const next = successorBase[state] + digit;
            if (used[next]) continue;
            const cls = rotationClass[next];
            const gain = cls >= 0 && !seenClass[cls] ? 1 : -5;
            const nextRemaining = remaining - Number(!(reference[state] & bit));
            const phaseAfter = nextPhase(phase, cls);
            const bonusAfter = accumulatedBonus + bonus(phaseAfter);
            if (score + gain + bonusAfter +
                tailScore(nextRemaining, next, phaseAfter, bonusAfter) < minScore) continue;
            if (cls >= 0) ++seenClass[cls];
            if (gain === 1) ++classes;
            route[depth] = digit;
            search(next, depth + 1, score + gain, bonusAfter, phaseAfter, nextRemaining);
            if (gain === 1) --classes;
            if (cls >= 0) --seenClass[cls];
        }
    }
    used[state] = 0;
}

seenClass[rotationClass[start]] = 1;
search(start, 0, 0, 0, 0, allowance);
console.log(JSON.stringify({
    catalogueWords: words.length, allowance, minScore, countRings, requireContact, ring76, allRotations,
    optimisticHits, hits, nodes, best,
}));
